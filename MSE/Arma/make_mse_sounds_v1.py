"""
MSE sound set v1: engine and repulsor sounds, synthesized from scratch with numpy.

Writes Ogg Vorbis files (44.1 kHz; exterior sounds mono so Arma positions them in 3D,
interior sounds stereo and muffled) into the addon's Sounds folder, plus a short demo that
plays start -> idle -> drive -> stop with the layers blended roughly the way config.cpp
blends them in game.

    python make_mse_sounds_v1.py [--out FST_Vehicles_Land_APC_MSE/Sounds] [--demo ../previews]

Needs numpy and an ffmpeg with libvorbis on PATH. Deterministic: the same seed gives the
same files.

Loops are seamless by construction: every tone and modulation has a whole number of cycles
in the loop, and noise is shaped in the frequency domain over the whole loop, so it wraps
without a click.
"""

import argparse
import os
import subprocess
import tempfile
import wave

import numpy as np

SR = 44100
LOOP = 4.0                      # loop length, seconds
N = int(SR * LOOP)
TAU = 2 * np.pi
rng = np.random.default_rng(41)  # the 41st


# ------------------------------------------------------------------ building blocks

def snap(f, length=LOOP):
    """Nearest frequency with a whole number of cycles in the loop (keeps loops seamless)."""
    return max(1, round(f * length)) / length


def tone(f, n=N, phase=0.0):
    t = np.arange(n) / SR
    return np.sin(TAU * snap(f, n / SR) * t + phase)


def lfo(f, depth, n=N):
    """1 + depth * sine, periodic over the loop."""
    return 1.0 + depth * tone(f, n)


def band_noise(lo, hi, n=N, tilt=0.0, seed=None):
    """Periodic noise shaped in the frequency domain: band lo..hi Hz with soft edges,
    tilt dB/octave above lo (negative = darker)."""
    g = np.random.default_rng(seed) if seed is not None else rng
    spec = np.fft.rfft(g.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    shape = 1 / (1 + (lo / np.maximum(f, 1e-3)) ** 4) / (1 + (f / hi) ** 4)
    if tilt:
        shape *= (np.maximum(f, lo) / lo) ** (tilt / 6.02)
    x = np.fft.irfft(spec * shape, n)
    return x / (np.abs(x).max() + 1e-9)


def lowpass(x, cutoff):
    """Circular (loop-safe) low-pass in the frequency domain."""
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(spec / (1 + (f / cutoff) ** 4), len(x))


def harmonics(f0, amps, n=N, detune=0.0):
    out = np.zeros(n)
    for k, a in enumerate(amps, 1):
        out += a * tone(f0 * k + detune * k, n, phase=k * 0.7)
    return out


def sat(x, drive=1.5):
    return np.tanh(drive * x) / np.tanh(drive)


def chirp_phase(f_of_t):
    """Phase for a time-varying frequency (Hz array)."""
    return TAU * np.cumsum(f_of_t) / SR


def env_adsr(n, a, d, s, r):
    t = np.arange(n) / SR
    tot = n / SR
    e = np.where(t < a, t / max(a, 1e-6),
                 np.where(t < a + d, 1 - (1 - s) * (t - a) / max(d, 1e-6), s))
    rel = np.clip((tot - t) / max(r, 1e-6), 0, 1)
    return e * rel


def normalize(x, rms_db=-18.0, peak_db=-1.0):
    rms = np.sqrt(np.mean(x ** 2)) + 1e-12
    x = x * (10 ** (rms_db / 20) / rms)
    peak = np.abs(x).max()
    if peak > 10 ** (peak_db / 20):
        x = x * (10 ** (peak_db / 20) / peak)
    return x


def stereoize(left, right):
    return np.stack([left, right], axis=1)


# ------------------------------------------------------------------ the sounds

def repulsor_hum(n=N, seed=1):
    """Hover field: a low droning hum whose detuned twin beats slowly (the 'wobble'),
    a faint shimmering field hiss on top, and a gentle flutter."""
    # 72 Hz with a buzzy, slowly falling harmonic series so it reads on small speakers too
    hum = harmonics(72, [0.8, 0.9, 0.75, 0.6, 0.45, 0.3, 0.2, 0.12, 0.08], n)
    twin = harmonics(72.5, [0.6, 0.6, 0.45, 0.3, 0.18], n)     # 0.5 Hz beating against 72 Hz
    sub = 0.18 * tone(36, n)
    whine = 0.12 * np.sin(TAU * snap(420, n / SR) * np.arange(n) / SR + 0.6 * tone(2.5, n))
    shimmer = 0.18 * band_noise(500, 2600, n, tilt=-3, seed=seed) * lfo(6.25, 0.5, n)
    field = 0.22 * band_noise(140, 650, n, seed=seed + 10) * lfo(0.75, 0.25, n)
    x = sat(0.45 * (hum + twin) * lfo(0.75, 0.12, n), 1.8) + sub + whine + shimmer + field
    return x


def repulsor_thrust(n=N, seed=2):
    """Repulsor push: a rushing airflow with a slow swirl and a thin rising energy whine."""
    rush = band_noise(120, 3500, n, tilt=-2.5, seed=seed) * lfo(0.75, 0.25, n) * lfo(3.25, 0.12, n)
    body = 0.6 * band_noise(40, 220, n, seed=seed + 5) * lfo(0.5, 0.2, n)
    whine = 0.18 * harmonics(880, [1.0, 0.3, 0.1], n) * lfo(1.25, 0.3, n)
    return rush + body + whine


def engine_loop(n=N, seed=3):
    """The engine drum: an electric generator hum (100 Hz, odd harmonics), a turbine whine
    from the drum's fins (blade-pass partials), a 12.5 Hz rotor throb and low rumble."""
    elec = harmonics(100, [1.0, 0.0, 0.45, 0.0, 0.25, 0.0, 0.14, 0.0, 0.08], n)
    turbine = (0.30 * tone(610, n) + 0.16 * tone(1220, n, 1.1) + 0.08 * tone(1830, n, 2.3)
               + 0.05 * tone(2440, n, 0.4)) * lfo(12.5, 0.35, n)
    rumble = 0.55 * band_noise(25, 140, n, seed=seed) * lfo(12.5, 0.4, n)
    hiss = 0.10 * band_noise(1500, 7000, n, tilt=-4, seed=seed + 7)
    return sat(0.5 * elec * lfo(0.5, 0.06, n), 1.4) + turbine + rumble + hiss


def interior(make, cutoff, seeds):
    """Muffled stereo cabin version: low-passed, decorrelated left/right, a little cabin boom."""
    chans = []
    for s in seeds:
        x = lowpass(make(seed=s), cutoff)
        x += 0.25 * lowpass(band_noise(40, 120, seed=s + 100), 200)
        chans.append(x)
    return stereoize(*chans)


def with_rate(make_fn, rate, n, seed):
    """Render a loop recipe at a time-varying playback rate (spin-up / spin-down)."""
    base = make_fn(n=N, seed=seed)
    pos = np.cumsum(rate) % N                                  # read the loop at a varying speed
    i0 = np.floor(pos).astype(int)
    frac = pos - i0
    return base[i0] * (1 - frac) + base[(i0 + 1) % N] * frac


def engine_start(dur=3.6):
    n = int(SR * dur)
    t = np.arange(n) / SR
    # relay clunk, then a charge-up sweep, then the drum and field spin up to idle
    clunk = (np.sin(TAU * 58 * t) * np.exp(-t / 0.07) + 0.6 * band_noise(200, 3000, n, seed=11)
             * np.exp(-t / 0.015)) * (t < 0.4)
    sweep_f = 90 * (700 / 90) ** np.clip((t - 0.15) / 1.6, 0, 1)
    sweep = 0.35 * np.sin(chirp_phase(sweep_f)) * np.clip((t - 0.15) / 0.2, 0, 1) * np.clip((2.4 - t) / 0.8, 0, 1)
    rate = 0.25 + 0.75 * (1 - np.exp(-np.clip(t - 0.25, 0, None) / 0.7))
    spin = np.clip((t - 0.2) / 1.2, 0, 1) ** 1.5
    eng = with_rate(engine_loop, rate, n, 3) * spin
    hum = with_rate(repulsor_hum, rate, n, 1) * np.clip((t - 0.9) / 1.4, 0, 1)
    x = 0.9 * clunk + sweep + 0.55 * eng + 0.45 * hum
    return x * np.clip((dur - t) / 0.35, 0, 1) ** 0.5             # gentle tail so it hands to the loop


def engine_stop(dur=3.4):
    n = int(SR * dur)
    t = np.arange(n) / SR
    rate = 0.2 + 0.8 * np.exp(-t / 0.9)
    fade = np.exp(-t / 1.0)
    eng = with_rate(engine_loop, rate, n, 3) * fade
    hum = with_rate(repulsor_hum, rate, n, 1) * np.exp(-t / 0.6)
    disc_f = 650 * (55 / 650) ** np.clip(t / 2.0, 0, 1)            # discharge whine falling away
    disc = 0.3 * np.sin(chirp_phase(disc_f)) * np.exp(-t / 0.9)
    tc = t - (dur - 0.45)
    relay = (tc > 0) * (np.sin(TAU * 70 * np.maximum(tc, 0)) * np.exp(-np.maximum(tc, 0) / 0.05)
                        + 0.4 * band_noise(300, 3000, n, seed=12) * np.exp(-np.maximum(tc, 0) / 0.01))
    return 0.55 * eng + 0.45 * hum + disc + 0.6 * relay


# ------------------------------------------------------------------ output

def write_ogg(path, x, quality=6):
    x = np.clip(x, -1, 1)
    pcm = (x * 32767).astype("<i2")
    ch = 1 if pcm.ndim == 1 else pcm.shape[1]
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wav_path = tmp.name
    with wave.open(wav_path, "wb") as w:
        w.setnchannels(ch)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav_path, "-c:a", "libvorbis",
                    "-q:a", str(quality), path], check=True)
    os.remove(wav_path)


def build(out_dir, demo_dir=None):
    os.makedirs(out_dir, exist_ok=True)
    sounds = {
        "MSE_EngineStart_v1.ogg": normalize(engine_start(), -17),
        "MSE_EngineStop_v1.ogg": normalize(engine_stop(), -18),
        "MSE_EngineLoop_Ext_v1.ogg": normalize(engine_loop(), -18),
        "MSE_EngineLoop_Int_v1.ogg": normalize(interior(engine_loop, 700, (31, 32)), -20),
        "MSE_RepulsorHum_Ext_v1.ogg": normalize(repulsor_hum(), -18),
        "MSE_RepulsorHum_Int_v1.ogg": normalize(interior(repulsor_hum, 500, (21, 22)), -20),
        "MSE_RepulsorThrust_Ext_v1.ogg": normalize(repulsor_thrust(), -18),
        "MSE_RepulsorThrust_Int_v1.ogg": normalize(interior(repulsor_thrust, 900, (41, 42)), -21),
    }
    for name, x in sounds.items():
        write_ogg(os.path.join(out_dir, name), x)
        print("wrote", name)
    if demo_dir:
        os.makedirs(demo_dir, exist_ok=True)
        write_ogg(os.path.join(demo_dir, "MSE_sounds_v1_demo.ogg"), demo(sounds))
        print("wrote MSE_sounds_v1_demo.ogg")
    return sounds


def demo(s):
    """Start, idle, drive off (pitch and thrust up), cruise, slow down, idle, stop: ~22 s."""
    start, stop = s["MSE_EngineStart_v1.ogg"], s["MSE_EngineStop_v1.ogg"]
    eng, hum, thr = s["MSE_EngineLoop_Ext_v1.ogg"], s["MSE_RepulsorHum_Ext_v1.ogg"], s["MSE_RepulsorThrust_Ext_v1.ogg"]
    body = 16.0
    n = int(SR * body)
    t = np.arange(n) / SR
    drive = np.interp(t, [0, 2.5, 5.5, 10.5, 13.0, 16.0], [0, 0, 1, 1, 0, 0])   # 0 idle .. 1 full
    rate_e = 0.95 + 0.30 * drive                  # matches config: engine pitch follows rpm
    rate_h = 0.97 + 0.08 * drive
    rate_t = 0.85 + 0.40 * drive

    def play(loop, rate):
        pos = np.cumsum(rate) % len(loop)
        i0 = np.floor(pos).astype(int)
        frac = pos - i0
        return loop[i0] * (1 - frac) + loop[(i0 + 1) % len(loop)] * frac

    mix = (0.55 + 0.45 * drive) * play(eng, rate_e) + 0.8 * play(hum, rate_h) + 1.1 * drive * play(thr, rate_t)
    xfade = int(SR * 0.4)
    head = start.copy()
    ramp = np.linspace(0, 1, xfade)
    mix[:xfade] *= ramp
    out = np.concatenate([head[:-xfade], head[-xfade:] * (1 - ramp) + mix[:xfade], mix[xfade:]])
    tail_ramp = np.linspace(1, 0, xfade)
    out[-xfade:] = out[-xfade:] * tail_ramp + stop[:xfade] * (1 - tail_ramp)
    out = np.concatenate([out, stop[xfade:]])
    return normalize(out, -16)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(here, "FST_Vehicles_Land_APC_MSE", "Sounds"))
    ap.add_argument("--demo", default=os.path.join(here, "..", "previews"))
    a = ap.parse_args()
    build(a.out, a.demo)
