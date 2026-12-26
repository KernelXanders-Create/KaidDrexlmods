"""
Write Arma 3 PAA textures (DXT1, full mip chain) from RGB images, with numpy only.

    from write_paa import write_paa_dxt1
    write_paa_dxt1("mse_hull_co.paa", rgb)      # rgb: uint8 array (H, W, 3), row 0 = top

Layout (as read by Arma and by the Arma 3 Object Builder add-on's PAA reader):
    uint16 type 0xFF01 (DXT1)
    TAGGs  "GGAT" + reversed 4-char name + uint32 length + data: AVGC, MAXC, OFFS
    uint16 0 (no palette)
    mipmaps: uint16 width, uint16 height, uint24 byte count, DXT1 blocks (not LZO compressed)
    terminator: uint16 0, uint16 0, uint16 0

Width and height must be powers of two, at least 4. Mipmaps run down to 4x4.
"""

import struct

import numpy as np


def _to565(c):
    c = np.clip(np.rint(c), 0, 255).astype(np.int32)
    return ((c[..., 0] * 31 + 127) // 255 << 11) | ((c[..., 1] * 63 + 127) // 255 << 5) | ((c[..., 2] * 31 + 127) // 255)


def _from565(v):
    r = ((v >> 11) & 31) * 255.0 / 31
    g = ((v >> 5) & 63) * 255.0 / 63
    b = (v & 31) * 255.0 / 31
    return np.stack([r, g, b], axis=-1)


def dxt1_encode(rgb):
    """Encode an (H, W, 3) uint8 image as DXT1 blocks, left to right, top to bottom."""
    h, w, _ = rgb.shape
    blocks = rgb.reshape(h // 4, 4, w // 4, 4, 3).transpose(0, 2, 1, 3, 4).reshape(-1, 16, 3).astype(np.float64)
    mean = blocks.mean(axis=1, keepdims=True)
    d = blocks - mean
    cov = np.einsum("bpi,bpj->bij", d, d)
    axis = np.ones((len(blocks), 3)) / np.sqrt(3)
    for _ in range(8):                                   # power iteration: principal colour axis
        axis = np.einsum("bij,bj->bi", cov, axis)
        axis /= np.maximum(np.linalg.norm(axis, axis=1, keepdims=True), 1e-9)
    t = np.einsum("bpi,bi->bp", d, axis)
    e0 = mean[:, 0] + t.max(axis=1, keepdims=True) * axis
    e1 = mean[:, 0] + t.min(axis=1, keepdims=True) * axis
    c0, c1 = _to565(e0), _to565(e1)
    swap = c0 < c1
    c0, c1 = np.where(swap, c1, c0), np.where(swap, c0, c1)
    p0, p1 = _from565(c0), _from565(c1)
    palette = np.stack([p0, p1, (2 * p0 + p1) / 3, (p0 + 2 * p1) / 3], axis=1)     # (b, 4, 3)
    dist = ((blocks[:, :, None, :] - palette[:, None, :, :]) ** 2).sum(axis=-1)    # (b, 16, 4)
    idx = dist.argmin(axis=2)
    idx[c0 == c1] = 0                                     # flat block: 3-colour mode, use colour 0
    table = (idx.astype(np.uint64) << (2 * np.arange(16, dtype=np.uint64))).sum(axis=1).astype(np.uint32)
    out = np.zeros(len(blocks), dtype=[("c0", "<u2"), ("c1", "<u2"), ("t", "<u4")])
    out["c0"], out["c1"], out["t"] = c0, c1, table
    return out.tobytes()


def mip_chain(rgb):
    levels = [rgb]
    while min(levels[-1].shape[:2]) > 4:
        a = levels[-1].astype(np.float32)
        a = (a[0::2, 0::2] + a[1::2, 0::2] + a[0::2, 1::2] + a[1::2, 1::2]) / 4
        levels.append(np.clip(np.rint(a), 0, 255).astype(np.uint8))
    return levels


def write_paa_dxt1(path, rgb):
    h, w, _ = rgb.shape
    if w & (w - 1) or h & (h - 1) or min(w, h) < 4:
        raise ValueError(f"PAA needs power-of-two sides of at least 4, got {w}x{h}")
    levels = mip_chain(rgb)
    if len(levels) > 16:
        raise ValueError("too many mip levels for the OFFS tag")
    avg = rgb.reshape(-1, 3).mean(axis=0)
    tagg_avgc = b"GGAT" + b"CGVA" + struct.pack("<I", 4) + bytes([int(avg[2]), int(avg[1]), int(avg[0]), 255])
    tagg_maxc = b"GGAT" + b"CXAM" + struct.pack("<I", 4) + b"\xff\xff\xff\xff"
    head_len = 2 + len(tagg_avgc) + len(tagg_maxc) + (8 + 4 + 64) + 2
    mips, offsets, pos = [], [], head_len
    for lv in levels:
        data = dxt1_encode(lv)
        lh, lw = lv.shape[:2]
        blob = struct.pack("<HH", lw, lh) + struct.pack("<I", len(data))[:3] + data
        offsets.append(pos)
        pos += len(blob)
        mips.append(blob)
    tagg_offs = b"GGAT" + b"SFFO" + struct.pack("<I", 64) + struct.pack("<16I", *(offsets + [0] * (16 - len(offsets))))
    with open(path, "wb") as f:
        f.write(struct.pack("<H", 0xFF01) + tagg_avgc + tagg_maxc + tagg_offs + struct.pack("<H", 0))
        for blob in mips:
            f.write(blob)
        f.write(b"\0" * 6)
    return len(levels)


def read_paa_dxt1(path):
    """Decode the top mip of a DXT1 PAA written above (for checks), as (H, W, 3) uint8."""
    d = open(path, "rb").read()
    assert struct.unpack_from("<H", d, 0)[0] == 0xFF01, "not DXT1"
    p = 2
    while d[p:p + 4] == b"GGAT":
        p += 8 + 4 + struct.unpack_from("<I", d, p + 8)[0]
    assert struct.unpack_from("<H", d, p)[0] == 0
    p += 2
    w, h = struct.unpack_from("<HH", d, p)
    n = struct.unpack("<I", d[p + 4:p + 7] + b"\0")[0]
    blk = np.frombuffer(d[p + 7:p + 7 + n], dtype=[("c0", "<u2"), ("c1", "<u2"), ("t", "<u4")])
    p0, p1 = _from565(blk["c0"].astype(np.int32)), _from565(blk["c1"].astype(np.int32))
    four = (blk["c0"] > blk["c1"])[:, None]
    pal2 = np.where(four, (2 * p0 + p1) / 3, (p0 + p1) / 2)
    pal3 = np.where(four, (p0 + 2 * p1) / 3, 0)
    pal = np.stack([p0, p1, pal2, pal3], axis=1)
    idx = (blk["t"][:, None].astype(np.uint64) >> (2 * np.arange(16, dtype=np.uint64))) & 3
    px = np.take_along_axis(pal, idx[..., None].astype(np.int64).repeat(3, axis=2), axis=1)
    img = px.reshape(h // 4, w // 4, 4, 4, 3).transpose(0, 2, 1, 3, 4).reshape(h, w, 3)
    return np.clip(np.rint(img), 0, 255).astype(np.uint8)
