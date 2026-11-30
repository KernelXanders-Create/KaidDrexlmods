"""
MSE weapon sound set v1: 50 mm bolt cannon and VLS missiles, synthesized with numpy.

Reuses the building blocks in make_mse_sounds_v1.py. Writes mono Ogg Vorbis files (44.1 kHz;
weapon sounds are 3D-positioned) into the addon's Sounds folder, plus a short listening demo.
Peaks are left at -2 dB or lower: Vorbis overshoots sharp transients, and a shot normalized
closer to full scale decodes above it and clips.

    python make_mse_weapon_sounds_v1.py [--out FST_Vehicles_Land_APC_MSE/Sounds] [--demo ../previews]

    MSE_Cannon50_Shot_0N_v1.ogg   the shot as heard near the vehicle (3 variations, picked at random)
    MSE_Cannon50_Tail_0N_v1.ogg   its echo and rumble rolling away across terrain (2 variations)
    MSE_VLS_Launch_0N_v1.ogg      a missile igniting and climbing out of its cell (2 variations)
    MSE_VLS_MissileFly_v1.ogg     the missile motor in flight, a seamless loop (ammo soundFly)

Deterministic: the same seeds give the same files.
"""

import argparse
import os

import numpy as np

from make_mse_sounds_v1 import (SR, TAU, band_noise, chirp_phase, lowpass, normalize, snap, tone,
                                lfo, write_ogg)


def fit(x, n):
    """Trim or zero-pad to n samples."""
    return x[:n] if len(x) >= n else np.concatenate([x, np.zeros(n - len(x))])


def noise(n, lo, hi, seed, tilt=0.0):
    return band_noise(lo, hi, n, tilt=tilt, seed=seed)


def decay(n, tau, delay=0.0):
    t = np.arange(n) / SR
    return np.where(t < delay, 0.0, np.exp(-np.maximum(t - delay, 0) / tau))


def reverb(x, seconds, damp_hz, seed, wet=0.6):
    """Synthetic outdoor reverb: convolve with exponentially decaying, low-passed noise."""
    n_ir = int(SR * seconds)
    rng = np.random.default_rng(seed)
    ir = rng.standard_normal(n_ir) * np.exp(-np.arange(n_ir) / (SR * seconds / 5))
    ir = lowpass(ir, damp_hz)
    ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
    n = len(x) + n_ir
    y = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)
    return np.concatenate([x, np.zeros(n_ir)]) * (1 - wet) + y * wet


def echoes(x, taps, seed):
    """Discrete terrain reflections: (delay s, gain, low-pass Hz) taps."""
    out = np.concatenate([x, np.zeros(int(SR * max(t for t, _, _ in taps)) + 1)])
    for t, g, lp in taps:
        i = int(SR * t)
        out[i:i + len(x)] += g * lowpass(x, lp)
    return out


# ------------------------------------------------------------------ 50 mm bolt cannon

def cannon_shot(seed, pitch=1.0, dur=1.1):
    """A heavy blaster-cannon bolt: sharp crack, chest punch, and the descending metallic
    'spring' zap with a plasma sizzle."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    crack = noise(n, 1500, 12000, seed, tilt=-1) * decay(n, 0.004)
    punch_f = 45 + 95 * np.exp(-t / 0.03)                      # 140 Hz dropping to 45 Hz
    punch = np.sin(chirp_phase(punch_f * pitch)) * decay(n, 0.11)
    zap_f = pitch * (230 + 1650 * np.exp(-t / 0.07))          # the blaster's falling pitch
    zap = np.zeros(n)
    for ratio, amp in ((1.0, 1.0), (1.51, 0.55), (2.27, 0.35), (3.1, 0.18)):   # inharmonic: metallic ring
        zap += amp * np.sin(chirp_phase(zap_f * ratio) + 0.8 * np.sin(TAU * 31 * t))
    zap *= decay(n, 0.16) * np.clip(t / 0.002, 0, 1)
    sizzle = noise(n, 2500, 9000, seed + 1) * decay(n, 0.09) * (1 + 0.5 * np.sin(TAU * 140 * t))
    body = noise(n, 80, 900, seed + 2) * decay(n, 0.05)
    x = 1.1 * crack + 1.3 * punch + 0.75 * zap + 0.35 * sizzle + 0.6 * body
    x = np.tanh(1.6 * x) / np.tanh(1.6)
    x *= np.clip((dur - t) / 0.15, 0, 1)
    return x


def cannon_tail(seed, dur=3.2):
    """What carries over distance: the low thump and a dulled zap, rolling off terrain."""
    dry = fit(cannon_shot(seed, pitch=0.96, dur=0.9), int(SR * 0.9))
    dry = lowpass(dry, 1400) + 0.6 * lowpass(dry, 300)
    x = echoes(dry, [(0.12, 0.55, 1200), (0.31, 0.42, 900), (0.58, 0.30, 700), (0.95, 0.22, 500),
                     (1.40, 0.14, 400)], seed)
    x = reverb(x, 2.4, 900, seed + 50, wet=0.65)
    n = int(SR * dur)
    x = fit(x, n)
    t = np.arange(n) / SR
    return x * np.clip((dur - t) / 0.6, 0, 1) * np.clip(t / 0.01, 0, 1)


# ------------------------------------------------------------------ VLS missile

def motor(n, seed, loop=False):
    """Rocket motor roar: a broadband rush with low-mid weight and fast crackle."""
    roar = noise(n, 120, 6000, seed, tilt=-3)
    low = noise(n, 40, 300, seed + 1)
    crackle_env = np.abs(noise(n, 20, 60, seed + 2))                 # random burble
    crackle = noise(n, 1500, 7000, seed + 3) * (0.5 + crackle_env)
    whine = 0.25 * (tone(1340, n) + 0.4 * tone(2010, n, 1.0)) * lfo(2.5 if loop else 2.3, 0.3, n)
    return roar + 0.8 * low + 0.35 * crackle + whine


def vls_launch(seed, dur=3.4):
    """Hatch-cell ejection pop, motor ignition, then the roar climbing away overhead."""
    n = int(SR * dur)
    t = np.arange(n) / SR
    pop = (np.sin(chirp_phase(40 + 140 * np.exp(-t / 0.02))) * decay(n, 0.09)
           + noise(n, 400, 6000, seed, tilt=-2) * decay(n, 0.012))
    ign_t = 0.10
    ignite = noise(n, 200, 9000, seed + 1, tilt=-1.5) * decay(n, 0.05, ign_t)
    climb = np.clip((t - ign_t) / 0.06, 0, 1) * np.exp(-np.maximum(t - 0.5, 0) / 1.1)
    m = motor(n, seed + 2)
    # as it climbs away the roar dulls: blend toward a low-passed copy
    away = np.clip((t - 0.4) / 2.0, 0, 1)
    m = (1 - away) * m + away * lowpass(m, 1200)
    sweep = 0.35 * np.sin(chirp_phase(500 + 900 * np.clip((t - ign_t) / 1.5, 0, 1))) * climb
    x = 1.2 * pop + 0.9 * ignite + 0.8 * m * climb + sweep
    x = reverb(x, 1.8, 1500, seed + 60, wet=0.35)[:n]
    return np.tanh(1.3 * x) / np.tanh(1.3) * np.clip((dur - t) / 0.4, 0, 1)


def missile_fly(seed=71, length=2.0):
    """Seamless in-flight motor loop for the missile's soundFly."""
    n = int(SR * length)
    return motor(n, seed, loop=True)


# ------------------------------------------------------------------ output

def build(out_dir, demo_dir=None):
    os.makedirs(out_dir, exist_ok=True)
    sounds = {}
    for k, (seed, pitch) in enumerate(((101, 1.0), (102, 0.96), (103, 1.04)), 1):
        sounds[f"MSE_Cannon50_Shot_0{k}_v1.ogg"] = normalize(cannon_shot(seed, pitch), -14, -2.5)
    for k, seed in enumerate((201, 202), 1):
        sounds[f"MSE_Cannon50_Tail_0{k}_v1.ogg"] = normalize(cannon_tail(seed), -18, -2)
    for k, seed in enumerate((301, 302), 1):
        sounds[f"MSE_VLS_Launch_0{k}_v1.ogg"] = normalize(vls_launch(seed), -14, -2)
    sounds["MSE_VLS_MissileFly_v1.ogg"] = normalize(missile_fly(), -18, -2)
    for name, x in sounds.items():
        write_ogg(os.path.join(out_dir, name), x)
        print("wrote", name)
    if demo_dir:
        os.makedirs(demo_dir, exist_ok=True)
        write_ogg(os.path.join(demo_dir, "MSE_weapons_v1_demo.ogg"), demo(sounds))
        print("wrote MSE_weapons_v1_demo.ogg")
    return sounds


def demo(s):
    """Four cannon shots with their tails, a pause, then a VLS launch flying off."""
    total = int(SR * 12)
    out = np.zeros(total)

    def add(x, at, gain=1.0):
        i = int(SR * at)
        j = min(total, i + len(x))
        out[i:j] += gain * x[:j - i]

    for k, at in enumerate((0.3, 1.1, 1.9, 2.7)):
        add(s[f"MSE_Cannon50_Shot_0{k % 3 + 1}_v1.ogg"], at)
        add(s[f"MSE_Cannon50_Tail_0{k % 2 + 1}_v1.ogg"], at + 0.02, 0.5)
    add(s["MSE_VLS_Launch_01_v1.ogg"], 6.0)
    fly = np.tile(s["MSE_VLS_MissileFly_v1.ogg"], 3)
    t = np.arange(len(fly)) / SR
    add(fly * np.clip(t / 0.4, 0, 1) * np.exp(-t / 1.4), 7.6, 0.45)
    return normalize(out, -16, -2)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(here, "FST_Vehicles_Land_APC_MSE", "Sounds"))
    ap.add_argument("--demo", default=os.path.join(here, "..", "previews"))
    a = ap.parse_args()
    build(a.out, a.demo)
