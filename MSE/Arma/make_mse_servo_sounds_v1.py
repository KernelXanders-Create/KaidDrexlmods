"""
MSE servo and VLS lid sound set v1, synthesized with numpy.

Reuses the building blocks in make_mse_sounds_v1.py. Writes mono Ogg Vorbis files (44.1 kHz,
3D-positioned) into the addon's Sounds folder, plus a short listening demo.

    python make_mse_servo_sounds_v1.py [--out FST_Vehicles_Land_APC_MSE/Sounds] [--demo ../previews]

    MSE_TurretServo_v1.ogg    turret traverse: heavy electric drive whine, gear mesh, rumble (2 s loop)
    MSE_GunServo_v1.ogg       gun elevation and the commander's sight: lighter, higher drive (2 s loop)
    MSE_VLS_LidsOpen_v1.ogg   pneumatic release, actuator whir, eight lids clunking open in a ripple
    MSE_VLS_LidsClose_v1.ogg  actuator whir down, eight lids seating, latches clicking home

Deterministic: the same seeds give the same files. Peaks are kept at -2 dB or lower, since
Vorbis overshoots sharp transients.
"""

import argparse
import os

import numpy as np

from make_mse_sounds_v1 import (SR, TAU, band_noise, chirp_phase, harmonics, lfo, lowpass, normalize,
                                snap, tone, write_ogg)

SERVO_LOOP = 2.0


# ------------------------------------------------------------------ servo loops

def servo(f0, gear, tooth_rate, rumble, seed, length=SERVO_LOOP):
    """Electric servo drive, seamless: every tone and modulation has whole cycles in the loop."""
    n = int(SR * length)
    t = np.arange(n) / SR
    vib = 0.004 * f0 * tone(6.0, n)                                  # slight motor speed wobble
    phase = TAU * snap(f0, length) * t + TAU * np.cumsum(vib) / SR
    whine = sum(a * np.sin(k * phase) for k, a in ((1, 1.0), (2, 0.6), (3, 0.35), (4, 0.25), (6, 0.12)))
    mesh = (harmonics(gear, [1.0, 0.45, 0.2], n)
            * (0.55 + 0.45 * np.abs(tone(tooth_rate, n))))           # gear teeth buzz
    rumb = rumble * band_noise(50, 320, n, seed=seed) * lfo(3.0, 0.2, n)
    hiss = 0.12 * band_noise(2000, 7000, n, tilt=-3, seed=seed + 1)
    ticks = np.zeros(n)                                              # backlash ticks, 8 per second
    click = band_noise(1500, 6000, int(SR * 0.006), seed=seed + 2) * np.exp(-np.arange(int(SR * 0.006)) / (SR * 0.0012))
    for i in range(int(8 * length)):
        j = int(i * SR / 8)
        ticks[j:j + len(click)] += click[:n - j]
    return 0.55 * whine + 0.35 * mesh + rumb + hiss + 0.25 * ticks


def turret_servo():
    return servo(f0=140, gear=560, tooth_rate=35, rumble=0.55, seed=401)


def gun_servo():
    return servo(f0=260, gear=1040, tooth_rate=52, rumble=0.2, seed=402)


# ------------------------------------------------------------------ VLS lids

def clunk(n, at, seed, heavy=1.0, ring=1.0):
    """A lid hitting its stop: low thump plus a short inharmonic metallic ring."""
    out = np.zeros(n)
    i = int(SR * at)
    m = min(n - i, int(SR * 0.4))
    if m <= 0:
        return out
    t = np.arange(m) / SR
    thump = np.sin(TAU * (75 + 40 * heavy) * t) * np.exp(-t / (0.018 + 0.012 * heavy))
    rng = np.random.default_rng(seed)
    f = 620 * (1 + 0.06 * rng.standard_normal())
    metal = sum(a * np.sin(TAU * f * r * t + rng.uniform(0, TAU)) for r, a in ((1, 1), (1.83, 0.6), (2.71, 0.35)))
    metal *= np.exp(-t / 0.06) * ring
    tap = band_noise(800, 6000, m, seed=seed) * np.exp(-t / 0.004)
    out[i:i + m] = heavy * thump + 0.25 * metal + 0.5 * tap
    return out


def lids(opening, seed, dur=1.8):
    n = int(SR * dur)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    if opening:
        hiss = band_noise(900, 8000, n, tilt=-1.5, seed=seed) * np.clip(t / 0.01, 0, 1) * np.exp(-t / 0.22)
        x += 0.55 * hiss
        whir_f = 300 + 320 * np.clip(t / 0.45, 0, 1)
        stops = 0.42
    else:
        whir_f = 620 - 300 * np.clip(t / 0.45, 0, 1)
        stops = 0.48
    whir_env = np.clip(t / 0.03, 0, 1) * np.clip((stops + 0.05 - t) / 0.08, 0, 1)
    whir = (np.sin(chirp_phase(whir_f)) + 0.4 * np.sin(chirp_phase(2 * whir_f))) * whir_env
    x += 0.35 * whir + 0.15 * band_noise(80, 400, n, seed=seed + 3) * whir_env
    for k in range(8):                                               # a ripple across the eight cells
        at = stops + k * 0.058 + rng.uniform(-0.01, 0.01)
        x += clunk(n, at, seed + 10 + k, heavy=0.8 if opening else 1.2, ring=1.0 if opening else 0.7)
    if not opening:                                                  # latches clicking home
        for k in range(8):
            at = stops + 0.52 + k * 0.045 + rng.uniform(-0.006, 0.006)
            i = int(SR * at)
            m = int(SR * 0.02)
            if i + m < n:
                x[i:i + m] += 0.8 * band_noise(2000, 9000, m, seed=seed + 40 + k) * np.exp(-np.arange(m) / (SR * 0.002))
    x = np.tanh(1.2 * x) / np.tanh(1.2)
    return x * np.clip((dur - t) / 0.2, 0, 1)


# ------------------------------------------------------------------ output

def build(out_dir, demo_dir=None):
    os.makedirs(out_dir, exist_ok=True)
    sounds = {
        "MSE_TurretServo_v1.ogg": normalize(turret_servo(), -18, -2),
        "MSE_GunServo_v1.ogg": normalize(gun_servo(), -20, -2),
        "MSE_VLS_LidsOpen_v1.ogg": normalize(lids(True, 501), -16, -2),
        "MSE_VLS_LidsClose_v1.ogg": normalize(lids(False, 502), -16, -2),
    }
    for name, x in sounds.items():
        write_ogg(os.path.join(out_dir, name), x)
        print("wrote", name)
    if demo_dir:
        os.makedirs(demo_dir, exist_ok=True)
        write_ogg(os.path.join(demo_dir, "MSE_servos_v1_demo.ogg"), demo(sounds))
        print("wrote MSE_servos_v1_demo.ogg")
    return sounds


def demo(s):
    """Turret slews (servo looped with soft start/stop), gun elevates, then lids open and close."""
    total = int(SR * 11)
    out = np.zeros(total)

    def add(x, at, gain=1.0):
        i = int(SR * at)
        j = min(total, i + len(x))
        out[i:j] += gain * x[:j - i]

    def slew(loop, seconds):
        y = np.tile(loop, int(np.ceil(seconds / SERVO_LOOP)))[:int(SR * seconds)]
        t = np.arange(len(y)) / SR
        return y * np.clip(t / 0.15, 0, 1) * np.clip((seconds - t) / 0.2, 0, 1)

    add(slew(s["MSE_TurretServo_v1.ogg"], 2.6), 0.3)
    add(slew(s["MSE_GunServo_v1.ogg"], 1.4), 3.4, 0.8)
    add(s["MSE_VLS_LidsOpen_v1.ogg"], 5.6)
    add(s["MSE_VLS_LidsClose_v1.ogg"], 8.4)
    return normalize(out, -18, -2)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(here, "FST_Vehicles_Land_APC_MSE", "Sounds"))
    ap.add_argument("--demo", default=os.path.join(here, "..", "previews"))
    a = ap.parse_args()
    build(a.out, a.demo)
