"""
MSE sound set v2: every MSE sound, reworked to be heavier and more realistic.

v1 leaned sci-fi (synth drones, blaster zaps, energy whines). v2 treats the MSE as a real heavy
hover vehicle: a gas turbine driving big lift fans (think hovercraft or an LCAC), a real 50 mm
autocannon, real missiles, hydraulic turret drives and thick armored lids. Every sound carries
more sub-bass and is loudness-limited for density ("oomph"), with peaks held under -2 dBFS
because Vorbis overshoots transients.

    python make_mse_sounds_v2.py [--out FST_Vehicles_Land_APC_Glaive/Sounds] [--demo ../previews]

Writes 20 Ogg Vorbis files (44.1 kHz; exterior and weapon sounds mono for 3D, interior sounds
stereo) with the same roles as v1, named *_v2.ogg, plus one demo that plays a short sortie.
Deterministic: the same seeds give the same files. Loops are seamless (whole-cycle tones,
frequency-domain noise, and a circular limiter).

Needs numpy and an ffmpeg with libvorbis. Shares low-level helpers with make_mse_sounds_v1.py.
"""

import argparse
import os

import numpy as np

from make_mse_sounds_v1 import SR, TAU, band_noise, chirp_phase, lowpass, snap, tone, write_ogg

LOOP = 4.0
N = int(SR * LOOP)


# ------------------------------------------------------------------ helpers

def t_of(n):
    return np.arange(n) / SR


def dec(n, tau, at=0.0):
    t = t_of(n)
    return np.where(t < at, 0.0, np.exp(-np.maximum(t - at, 0) / tau))


def burst(n, at, length):
    """Index slice helper: (start, stop) clipped to n."""
    i = int(SR * at)
    return i, min(n, i + int(SR * length))


def lfo(f, depth, n=N):
    return 1.0 + depth * tone(f, n)


def slow_wander(n, seed, lo=0.2, hi=2.0, depth=0.15):
    """Smooth random level wander (periodic over n), for unsteady real-world sources."""
    w = band_noise(lo, hi, n, seed=seed)
    return 1.0 + depth * w


def harmonics(f0, amps, n=N, length=None):
    length = length or n / SR
    out = np.zeros(n)
    for k, a in enumerate(amps, 1):
        out += a * np.sin(TAU * snap(f0 * k, length) * t_of(n) + 0.9 * k)
    return out


def low_shelf(x, f, gain_db):
    """Circular low-shelf: boost below f by gain_db."""
    spec = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    g = 10 ** (gain_db / 20)
    shape = 1 + (g - 1) / (1 + (fr / f) ** 2)
    return np.fft.irfft(spec * shape, len(x))


def sat(x, drive):
    return np.tanh(drive * x) / np.tanh(drive)


def limiter(x, ceiling_db=-2.0, release=0.06, loop=False):
    """Peak limiter (2 ms look-ahead, smooth release). loop=True keeps a loop seamless."""
    if loop:
        y = limiter(np.concatenate([x, x, x]), ceiling_db, release)
        return y[len(x):2 * len(x)]
    c = 10 ** (ceiling_db / 20)
    need = np.minimum(1.0, c / (np.abs(x) + 1e-9))
    w = int(SR * 0.002)
    padded = np.concatenate([need, np.ones(w)])
    ahead = np.lib.stride_tricks.sliding_window_view(padded, w + 1).min(axis=1)[:len(x)]
    g = np.empty_like(ahead)
    a = np.exp(-1 / (SR * release))
    cur = 1.0
    for i, v in enumerate(ahead):               # instant attack, exponential release
        cur = v if v < cur else v + (cur - v) * a
        g[i] = cur
    return x * g


# Tonal balance targets: % of energy in sub (<60 Hz), low (60-250), mid (250-2k), high (>2k).
# Heavier than v1 throughout, but full range: the mids are where the ear judges loudness and
# realism, and small speakers and headsets cannot play the sub band at all.
BANDS = ((0, 60), (60, 250), (250, 2000), (2000, SR / 2))
CENTRES = (35.0, 125.0, 700.0, 5000.0)


def balance(x, target, max_db=12.0, passes=8):
    """Smooth FFT EQ toward a target band balance (circular, so loops stay seamless)."""
    if x.ndim == 2:
        return np.stack([balance(x[:, c], target, max_db, passes) for c in range(x.shape[1])], axis=1)
    target = np.array(target, float) / sum(target)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    lf = np.log(np.maximum(fr, 1.0))
    spec = np.fft.rfft(x)
    lim = 10 ** (max_db / 20)
    total = np.ones_like(fr)
    for _ in range(passes):
        p = np.abs(spec * total) ** 2
        e = np.array([p[(fr >= a) & (fr < b)].sum() for a, b in BANDS]) / p.sum()
        g = np.clip(np.sqrt(target / np.maximum(e, 1e-9)), 1 / lim, lim)
        total *= np.interp(lf, np.log(CENTRES), g)
        total = np.clip(total, 1 / lim, lim)
    return np.fft.irfft(spec * total, len(x))


def level(x, rms_db, ceiling_db=-2.0, loop=False):
    """Set loudness, then limit peaks: denser and punchier than plain normalizing."""
    x = x * (10 ** (rms_db / 20) / (np.sqrt(np.mean(x ** 2)) + 1e-12))
    if x.ndim == 2:                       # stereo interior loops: limit each channel, seamlessly
        return np.stack([limiter(x[:, c], ceiling_db, loop=True) for c in range(x.shape[1])], axis=1)
    return limiter(x, ceiling_db, loop=loop)


def play_rate(loop_x, rate):
    """Read a loop at a time-varying rate (spool up/down)."""
    pos = np.cumsum(rate) % len(loop_x)
    i0 = np.floor(pos).astype(int)
    frac = pos - i0
    return loop_x[i0] * (1 - frac) + loop_x[(i0 + 1) % len(loop_x)] * frac


def reverb(x, seconds, damp_hz, seed, wet):
    n_ir = int(SR * seconds)
    rng = np.random.default_rng(seed)
    ir = lowpass(rng.standard_normal(n_ir) * np.exp(-t_of(n_ir) / (seconds / 5)), damp_hz)
    ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
    n = len(x) + n_ir
    y = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)
    return np.concatenate([x, np.zeros(n_ir)]) * (1 - wet) + y * wet


def interior(x, cutoff, seeds, boom=0.35):
    """Inside the hull: muffled, boomy, decorrelated stereo."""
    chans = []
    for s in seeds:
        jitter = np.roll(x, int(SR * 0.0007 * (s % 3)))
        y = lowpass(jitter, cutoff) + boom * lowpass(band_noise(28, 90, len(x), seed=s), 120)
        chans.append(low_shelf(y, 90, 5))
    return np.stack(chans, axis=1)


# ------------------------------------------------------------------ engine and lift fans

def engine_loop(seed=3):
    """Gas turbine and drivetrain: brown combustion/exhaust roar, a rough gearbox drone,
    a subtle compressor whine with noisy sidebands, sub rumble."""
    roar = band_noise(22, 2500, N, tilt=-3.2, seed=seed) * slow_wander(N, seed + 1)
    drone = harmonics(41, [1.0, 0.85, 0.55, 0.4, 0.28, 0.18, 0.1])
    drone *= 1 + 0.25 * band_noise(4, 35, N, seed=seed + 2)            # irregular, mechanical
    whine = (0.10 * tone(1150, N) + 0.05 * tone(2300, N, 1.0)) * (1 + 0.6 * band_noise(40, 220, N, seed=seed + 3))
    clatter = 0.10 * band_noise(500, 3500, N, seed=seed + 4) * (1 + 0.8 * np.abs(tone(20.5, N)))
    sub = 0.3 * tone(30.75, N) * slow_wander(N, seed + 5, depth=0.25)
    x = 1.0 * roar + 0.55 * sat(0.6 * drone, 1.8) + whine + clatter + sub
    return low_shelf(x, 120, 3)


def lift_fans(seed=1):
    """The 'repulsors' as real lift fans: blade-pass thrum (58 Hz and harmonics), turbulent
    air chopped at the blade rate, deep unsteady rumble."""
    bp = 58.0
    thrum = harmonics(bp, [1.0, 0.7, 0.45, 0.3, 0.18, 0.1])
    chop = 0.55 + 0.45 * np.abs(np.sin(TAU * snap(bp / 2) * t_of(N)))
    turb = band_noise(60, 3500, N, tilt=-2.8, seed=seed) * chop
    rumble = band_noise(18, 110, N, seed=seed + 1) * slow_wander(N, seed + 2, depth=0.3)
    x = 0.5 * sat(0.7 * thrum, 1.6) * slow_wander(N, seed + 3, depth=0.12) + 0.9 * turb + 0.6 * rumble
    return low_shelf(x, 100, 3)


def airflow(seed=2):
    """Thrust: a heavy rush of displaced air with gusts, low roar and a little grit."""
    rush = band_noise(30, 4500, N, tilt=-3.5, seed=seed) * slow_wander(N, seed + 1, 0.3, 3.0, 0.3)
    low = band_noise(20, 140, N, seed=seed + 2) * slow_wander(N, seed + 3, depth=0.35)
    grit = 0.12 * band_noise(2500, 8000, N, seed=seed + 4) * np.abs(band_noise(2, 12, N, seed=seed + 5))
    return low_shelf(rush + 1.1 * low + grit, 110, 5)


def engine_start(eng, fans, dur=4.4):
    """Starter motor winding up, a heavy ignition whump, then turbine and fans spooling up."""
    n = int(SR * dur)
    t = t_of(n)
    starter_f = 180 + 520 * np.clip(t / 0.9, 0, 1) ** 0.7
    starter = (np.sin(chirp_phase(starter_f)) + 0.5 * np.sin(chirp_phase(2 * starter_f))) * \
        (1 + 0.5 * band_noise(80, 400, n, seed=21)) * np.clip(t / 0.05, 0, 1) * np.clip((1.3 - t) / 0.4, 0, 1)
    ign = 0.8
    whump = np.sin(chirp_phase(32 + 50 * np.exp(-np.maximum(t - ign, 0) / 0.05))) * dec(n, 0.35, ign) \
        + band_noise(30, 1500, n, tilt=-4, seed=22) * dec(n, 0.25, ign)
    rate = np.where(t < ign, 0.0, 0.2 + 0.8 * (1 - np.exp(-np.maximum(t - ign, 0) / 0.9)))
    spool = np.clip((t - ign) / 1.8, 0, 1) ** 1.2
    x = 0.3 * starter + 1.2 * whump + 0.9 * play_rate(eng, rate) * spool \
        + 0.7 * play_rate(fans, rate) * np.clip((t - ign - 0.5) / 2.0, 0, 1)
    return x * np.clip((dur - t) / 0.4, 0, 1) ** 0.5


def engine_stop(eng, fans, dur=4.0):
    """Turbine and fans spooling down, then the hull settling onto its skids with a thud."""
    n = int(SR * dur)
    t = t_of(n)
    rate = 0.12 + 0.88 * np.exp(-t / 1.0)
    x = 0.9 * play_rate(eng, rate) * np.exp(-t / 1.3) + 0.8 * play_rate(fans, rate) * np.exp(-t / 0.9)
    settle = 2.3
    thud = np.sin(chirp_phase(30 + 35 * np.exp(-np.maximum(t - settle, 0) / 0.04))) * dec(n, 0.22, settle) \
        + 0.6 * band_noise(60, 1200, n, tilt=-3, seed=23) * dec(n, 0.06, settle)
    creak = 0.15 * band_noise(300, 1500, n, seed=24) * dec(n, 0.3, settle + 0.05)
    return x + 1.3 * thud + creak


# ------------------------------------------------------------------ 50 mm autocannon

def cannon_shot(seed, dur=1.0):
    """A real 50 mm round: supersonic crack, a big low muzzle boom, blast body, then the
    breech cycling (heavy clank) about 45 ms later."""
    n = int(SR * dur)
    t = t_of(n)
    crack = band_noise(300, 14000, n, tilt=-1, seed=seed) * dec(n, 0.0035)
    boom_f = 34 + 60 * np.exp(-t / 0.025)
    boom = np.sin(chirp_phase(boom_f)) * dec(n, 0.11) * np.clip(t / 0.0015, 0, 1)
    body = np.sin(TAU * 110 * t) * dec(n, 0.045) + band_noise(50, 4000, n, tilt=-2, seed=seed + 1) * dec(n, 0.09)
    slap = band_noise(250, 2500, n, seed=seed + 4) * dec(n, 0.025)          # the hard mid "slap" of the blast
    rng = np.random.default_rng(seed)
    a = 0.045 + rng.uniform(-0.004, 0.004)
    tb = np.maximum(t - a, 0)
    clank = (t > a) * (sum(g * np.sin(TAU * f * tb) for f, g in ((410, 1.0), (930, 0.6), (1710, 0.35)))
                       * np.exp(-tb / 0.035) + 0.8 * np.sin(TAU * 140 * tb) * np.exp(-tb / 0.03))
    x = 1.3 * crack + 1.1 * boom + 1.4 * body + 0.9 * slap + 0.45 * clank
    x = sat(low_shelf(x, 90, 3), 2.4)
    return x * np.clip((dur - t) / 0.2, 0, 1)


def cannon_tail(seed, dur=4.2):
    """Over distance: a low, rolling report and terrain echoes (thunder-like)."""
    dry = lowpass(cannon_shot(seed, 0.8), 700)
    dry = dry + 0.4 * lowpass(dry, 160)
    n_d = len(dry)
    x = np.concatenate([dry, np.zeros(int(SR * 3.0))])
    for d, g, lp in ((0.22, 0.6, 600), (0.47, 0.5, 450), (0.85, 0.38, 380), (1.3, 0.3, 300),
                     (1.9, 0.22, 250), (2.6, 0.15, 220)):
        i = int(SR * d)
        x[i:i + n_d] += g * lowpass(dry, lp)
    x = reverb(x, 3.2, 850, seed + 50, wet=0.6)
    n = int(SR * dur)
    x = x[:n] if len(x) >= n else np.concatenate([x, np.zeros(n - len(x))])
    t = t_of(n)
    return low_shelf(x, 100, 2) * np.clip((dur - t) / 0.8, 0, 1)


# ------------------------------------------------------------------ missiles

def motor_roar(n, seed, loopable=False):
    """Solid rocket motor: a harsh broadband roar with strong low end and crackle."""
    roar = band_noise(35, 8000, n, tilt=-2.8, seed=seed)
    low = band_noise(20, 160, n, seed=seed + 1)
    crack_env = np.clip(band_noise(12, 90, n, seed=seed + 2), 0, None) ** 2     # sparse impulsive bursts
    crackle = band_noise(600, 7000, n, seed=seed + 3) * (0.2 + 3.0 * crack_env)
    return low_shelf(roar + 1.0 * low + 0.45 * crackle, 100, 4)


def vls_launch(seed, dur=4.0):
    """Cold-launch ejection thump, motor ignition, then the roar climbing away and dulling."""
    n = int(SR * dur)
    t = t_of(n)
    eject = np.sin(chirp_phase(30 + 70 * np.exp(-t / 0.03))) * dec(n, 0.18) \
        + band_noise(60, 900, n, seed=seed) * dec(n, 0.12)
    ign = 0.18
    onset = np.clip((t - ign) / 0.03, 0, 1)
    m = motor_roar(n, seed + 1)
    away = np.clip((t - 0.5) / 2.6, 0, 1)
    m = (1 - away) * m + away * lowpass(m, 900)
    climb = onset * np.exp(-np.maximum(t - 0.7, 0) / 1.3)
    ign_bang = band_noise(80, 6000, n, tilt=-2, seed=seed + 2) * dec(n, 0.04, ign)
    x = 1.4 * eject + 1.0 * m * climb + 0.9 * ign_bang
    x = reverb(x, 2.2, 1200, seed + 60, wet=0.3)[:n]
    return sat(x, 1.5) * np.clip((dur - t) / 0.5, 0, 1)


def missile_fly(seed=71):
    n = int(SR * 2.0)
    return motor_roar(n, seed, loopable=True)


# ------------------------------------------------------------------ turret drives and lids

def drive(motor_hz, tooth_hz, seed, hydraulic):
    """Turret drive (2 s loop): a noisy motor, gearbox rumble chopped at the ring-gear tooth
    rate, irregular backlash rattle and a hydraulic pump hiss."""
    n = int(SR * 2.0)
    t = t_of(n)
    motor = harmonics(motor_hz, [1.0, 0.6, 0.35, 0.2], n, 2.0) * (1 + 0.5 * band_noise(30, 300, n, seed=seed))
    gear = band_noise(40, 600, n, tilt=-2, seed=seed + 1) * (0.5 + 0.5 * np.abs(np.sin(TAU * snap(tooth_hz, 2.0) * t)))
    rng = np.random.default_rng(seed + 2)
    rattle = np.zeros(n)
    click = band_noise(500, 4000, int(SR * 0.01), seed=seed + 3) * np.exp(-t_of(int(SR * 0.01)) / 0.002)
    for _ in range(13):                                          # irregular, but inside the loop
        j = rng.integers(0, n - len(click))
        rattle[j:j + len(click)] += rng.uniform(0.4, 1.0) * click
    hiss = band_noise(900, 5000, n, tilt=-2, seed=seed + 4) * (1 + 0.3 * tone(3.0, n))
    x = 0.35 * motor + 1.0 * gear + 0.35 * rattle + hydraulic * hiss
    return low_shelf(x, 150, 5)


def steel_clunk(n, at, seed, heavy):
    """Thick armor plate hitting a stop: a low thud and a few low plate modes, short."""
    out = np.zeros(n)
    i, j = burst(n, at, 0.5)
    m = j - i
    if m <= 0:
        return out
    tt = t_of(m)
    rng = np.random.default_rng(seed)
    thud = np.sin(TAU * (55 + 20 * heavy) * tt) * np.exp(-tt / (0.05 + 0.03 * heavy))
    modes = sum(g * np.sin(TAU * f * (1 + 0.04 * rng.standard_normal()) * tt + rng.uniform(0, TAU))
                * np.exp(-tt / d) for f, g, d in ((180, 1.0, 0.09), (310, 0.7, 0.07), (470, 0.45, 0.05),
                                                  (690, 0.25, 0.035)))
    hit = band_noise(200, 3500, m, tilt=-2, seed=seed) * np.exp(-tt / 0.008)
    out[i:j] = heavy * 1.4 * thud + 0.45 * modes + 0.6 * hit
    return out


def lids(opening, seed, dur=2.0):
    n = int(SR * dur)
    t = t_of(n)
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    move_end = 0.45 if opening else 0.5
    env = np.clip(t / 0.04, 0, 1) * np.clip((move_end + 0.05 - t) / 0.1, 0, 1)
    pump_f = (170 + 70 * np.clip(t / move_end, 0, 1)) if opening else (240 - 70 * np.clip(t / move_end, 0, 1))
    pump = (np.sin(chirp_phase(pump_f)) + 0.5 * np.sin(chirp_phase(2 * pump_f))) * (1 + 0.6 * band_noise(30, 200, n, seed=seed))
    x += 0.25 * pump * env + 0.35 * band_noise(500, 4000, n, tilt=-2, seed=seed + 1) * env
    if opening:
        x += 0.45 * band_noise(300, 5000, n, tilt=-2, seed=seed + 2) * dec(n, 0.15)   # pressure release
    for k in range(8):
        at = move_end + k * 0.06 + rng.uniform(-0.01, 0.01)
        x += steel_clunk(n, at, seed + 10 + k, heavy=0.9 if opening else 1.3)
    if not opening:                                               # locking bolts: short scrape + click
        for k in range(8):
            at = move_end + 0.6 + k * 0.045 + rng.uniform(-0.006, 0.006)
            i, j = burst(n, at, 0.035)
            tt = t_of(j - i)
            x[i:j] += 0.4 * band_noise(800, 5000, j - i, seed=seed + 40 + k) * np.exp(-tt / 0.008)
    x = sat(low_shelf(x, 120, 5), 1.4)
    return x * np.clip((dur - t) / 0.25, 0, 1)


# ------------------------------------------------------------------ build

def build(out_dir, demo_dir=None):
    os.makedirs(out_dir, exist_ok=True)
    eng, fans, air = engine_loop(), lift_fans(), airflow()
    eng = balance(eng, (30, 45, 22, 3))
    fans = balance(fans, (30, 50, 17, 3))
    air = balance(air, (22, 45, 27, 6))
    s = {
        "Glaive_EngineStart_v2.ogg": level(balance(engine_start(eng, fans), (30, 45, 22, 3)), -14),
        "Glaive_EngineStop_v2.ogg": level(balance(engine_stop(eng, fans), (35, 45, 18, 2)), -15),
        "Glaive_EngineLoop_Ext_v2.ogg": level(eng, -15, loop=True),
        "Glaive_EngineLoop_Int_v2.ogg": level(balance(interior(eng, 450, (31, 32)), (40, 50, 9, 1)), -15),
        "Glaive_RepulsorHum_Ext_v2.ogg": level(fans, -15, loop=True),
        "Glaive_RepulsorHum_Int_v2.ogg": level(balance(interior(fans, 380, (21, 22)), (40, 52, 7, 1)), -15),
        "Glaive_RepulsorThrust_Ext_v2.ogg": level(air, -15, loop=True),
        "Glaive_RepulsorThrust_Int_v2.ogg": level(balance(interior(air, 600, (41, 42)), (35, 55, 9, 1)), -16),
        "Glaive_VLS_MissileFly_v2.ogg": level(balance(missile_fly(), (18, 38, 32, 12)), -14, loop=True),
        "Glaive_TurretServo_v2.ogg": level(balance(drive(95, 22, 401, hydraulic=0.12), (8, 62, 27, 3)), -16, loop=True),
        "Glaive_GunServo_v2.ogg": level(balance(drive(150, 34, 402, hydraulic=0.25), (5, 50, 40, 5)), -18, loop=True),
        "Glaive_VLS_LidsOpen_v2.ogg": level(balance(lids(True, 501), (6, 64, 27, 3)), -14),
        "Glaive_VLS_LidsClose_v2.ogg": level(balance(lids(False, 502), (6, 64, 27, 3)), -14),
    }
    for k, seed in enumerate((101, 102, 103), 1):
        # moderate loudness: pushing a shot harder only makes the limiter eat the crack (the mids)
        s[f"Glaive_Cannon50_Shot_0{k}_v2.ogg"] = level(balance(cannon_shot(seed), (35, 38, 22, 5)), -13)
    for k, seed in enumerate((201, 202), 1):
        s[f"Glaive_Cannon50_Tail_0{k}_v2.ogg"] = level(balance(cannon_tail(seed), (50, 38, 11, 1)), -15)
    for k, seed in enumerate((301, 302), 1):
        s[f"Glaive_VLS_Launch_0{k}_v2.ogg"] = level(balance(vls_launch(seed), (25, 40, 28, 7)), -11)
    for name, x in s.items():
        write_ogg(os.path.join(out_dir, name), x)
        print("wrote", name)
    if demo_dir:
        os.makedirs(demo_dir, exist_ok=True)
        write_ogg(os.path.join(demo_dir, "MSE_sounds_v2_demo.ogg"), demo(s))
        print("wrote MSE_sounds_v2_demo.ogg")
    return s


def demo(s):
    """A short sortie: start, idle, turret slew and gun lay, two cannon bursts, VLS lids open,
    launch, lids close, drive off and back, stop. About 40 s."""
    total = int(SR * 41)
    out = np.zeros(total)

    def add(x, at, gain=1.0):
        i = int(SR * at)
        j = min(total, i + len(x))
        out[i:j] += gain * x[:j - i]

    def loop_for(x, seconds, fade=0.25):
        y = np.tile(x, int(np.ceil(seconds * SR / len(x))))[:int(SR * seconds)]
        tt = t_of(len(y))
        return y * np.clip(tt / fade, 0, 1) * np.clip((seconds - tt) / fade, 0, 1)

    start, stop = s["Glaive_EngineStart_v2.ogg"], s["Glaive_EngineStop_v2.ogg"]
    add(start, 0.0)
    run0, run1 = 4.2, 36.0
    seconds = run1 - run0
    tt = t_of(int(SR * seconds))
    drive_amt = np.interp(tt, [0, 22, 25, 30, 33, seconds], [0, 0, 1, 1, 0, 0])
    eng = play_rate(s["Glaive_EngineLoop_Ext_v2.ogg"], 0.95 + 0.3 * drive_amt)
    fans = play_rate(s["Glaive_RepulsorHum_Ext_v2.ogg"], 0.97 + 0.08 * drive_amt)
    air = play_rate(s["Glaive_RepulsorThrust_Ext_v2.ogg"], 0.85 + 0.4 * drive_amt)
    bed = (0.5 + 0.4 * drive_amt) * eng + 0.55 * fans + 0.9 * drive_amt * air
    bed *= np.clip(tt / 0.4, 0, 1) * np.clip((seconds - tt) / 0.4, 0, 1)
    add(bed, run0, 0.8)
    add(loop_for(s["Glaive_TurretServo_v2.ogg"], 2.2), 6.0, 0.8)
    add(loop_for(s["Glaive_GunServo_v2.ogg"], 1.0), 8.4, 0.7)
    for b, at in enumerate((10.0, 12.2)):
        for k in range(3):
            add(s[f"Glaive_Cannon50_Shot_0{(b + k) % 3 + 1}_v2.ogg"], at + k * 0.75, 1.0)
            add(s[f"Glaive_Cannon50_Tail_0{(b + k) % 2 + 1}_v2.ogg"], at + k * 0.75 + 0.02, 0.45)
    add(s["Glaive_VLS_LidsOpen_v2.ogg"], 16.0, 0.9)
    add(s["Glaive_VLS_Launch_01_v2.ogg"], 17.6, 1.0)
    fly = loop_for(s["Glaive_VLS_MissileFly_v2.ogg"], 4.0, 0.3) * np.exp(-t_of(int(SR * 4.0)) / 1.3)
    add(fly, 18.9, 0.5)
    add(s["Glaive_VLS_LidsClose_v2.ogg"], 22.0, 0.9)
    add(stop, run1 - 0.4)
    return level(out, -15)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(here, "FST_Vehicles_Land_APC_Glaive", "Sounds"))
    ap.add_argument("--demo", default=os.path.join(here, "..", "previews"))
    a = ap.parse_args()
    build(a.out, a.demo)
