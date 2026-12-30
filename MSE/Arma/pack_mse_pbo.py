"""
Pack the MSE addon folder into a PBO for quick in-game testing, without Arma tools.

    python pack_mse_pbo.py [addon folder] [out.pbo]

Defaults: FST_Vehicles_Land_APC_Glaive/ -> FST_Vehicles_Land_APC_Glaive.pbo next to this script.

This is an UNBINARIZED test build: config.cpp goes in as text and the model as the MLOD P3D
that export_mse_p3d.py writes. Arma loads both, but slower than a binarized build. For a
release build, pack the same folder with Arma 3 Tools' Addon Builder (binarize on) or the
team's usual pipeline instead (see MSE_test_guide_v1.md).

Only the files the addon needs are packed: config.cpp, model.cfg, stringtable.xml,
Functions/*.sqf, Sounds/*.ogg, Data/*.paa and the .p3d. The PBO prefix is the folder's path in the FST
source tree, which is what config.cpp's model, sound and function paths start with.
"""

import hashlib
import os
import struct
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PREFIX = r"FST\FST_Vehicles\FST_Vehicles_Land\FST_Vehicles_Land_APC\FST_Vehicles_Land_APC_Glaive"
TOP_FILES = ("config.cpp", "model.cfg", "stringtable.xml")
SUBDIRS = {"Functions": (".sqf",), "Sounds": (".ogg",), "Data": (".paa", ".rvmat")}


def collect(folder):
    files = [f for f in TOP_FILES if os.path.isfile(os.path.join(folder, f))]
    files += sorted(f for f in os.listdir(folder) if f.lower().endswith(".p3d"))
    for sub, exts in SUBDIRS.items():
        d = os.path.join(folder, sub)
        if os.path.isdir(d):
            files += [f"{sub}/{f}" for f in sorted(os.listdir(d)) if f.lower().endswith(exts)]
    missing = [f for f in TOP_FILES if f not in files]
    if missing or not any(f.lower().endswith(".p3d") for f in files):
        raise SystemExit(f"addon folder is incomplete (missing {missing or 'the .p3d'}): run export_mse_p3d.py first")
    return files


def pack(folder, out):
    files = collect(folder)
    stamp = int(time.time())
    blobs = [open(os.path.join(folder, f), "rb").read() for f in files]
    head = bytearray()
    # header entry carrying the properties (packing method "Vers")
    head += b"\0" + struct.pack("<5I", 0x56657273, 0, 0, 0, 0)
    head += b"prefix\0" + PREFIX.encode("ascii") + b"\0" + b"\0"
    for name, data in zip(files, blobs):
        head += name.replace("/", "\\").encode("ascii") + b"\0"
        head += struct.pack("<5I", 0, len(data), 0, stamp, len(data))
    head += b"\0" + struct.pack("<5I", 0, 0, 0, 0, 0)          # end of the entry list
    body = bytes(head) + b"".join(blobs)
    with open(out, "wb") as f:
        f.write(body + b"\0" + hashlib.sha1(body).digest())
    return files


def verify(out, folder):
    """Read the PBO back: header, every file's bytes against its source, and the checksum."""
    d = open(out, "rb").read()
    body, tail = d[:-21], d[-21:]
    assert tail[0] == 0 and hashlib.sha1(body).digest() == tail[1:], "bad checksum"
    p = 0

    def asciiz():
        nonlocal p
        e = d.index(b"\0", p)
        s = d[p:e].decode("ascii")
        p = e + 1
        return s

    assert asciiz() == "" and struct.unpack_from("<I", d, p)[0] == 0x56657273
    p += 20
    props = {}
    while True:
        k = asciiz()
        if not k:
            break
        props[k] = asciiz()
    entries = []
    while True:
        name = asciiz()
        size = struct.unpack_from("<5I", d, p)[4]
        p += 20
        if not name:
            break
        entries.append((name, size))
    for name, size in entries:
        src = open(os.path.join(folder, name.replace("\\", os.sep)), "rb").read()
        assert d[p:p + size] == src, f"{name} differs from its source"
        p += size
    assert p == len(body), "data does not end where the checksum starts"
    return props, entries


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "FST_Vehicles_Land_APC_Glaive")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "FST_Vehicles_Land_APC_Glaive.pbo")
    files = pack(folder, out)
    props, entries = verify(out, folder)
    print(f"packed {len(entries)} files into {out} ({os.path.getsize(out)} bytes), prefix {props['prefix']}")
    print("read back: every file matches its source and the checksum is valid")
