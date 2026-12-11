#!/usr/bin/env python3
"""Generate an ORIGINAL rock-style Christmas soundtrack (synthesized, royalty-free by construction).

Usage: python generate_soundtrack.py --out soundtrack.wav [--bpm 132] [--seconds 60] [--seed 7]

Driving drums, overdriven guitar-like power chords, bass, sleigh bells and an original festive melody
(no existing song or recognisable carol). Exactly --seconds long, short fade-in, 2.5 s fade-out,
peak normalised to about -3 dBFS so it sits under the visuals. Writes 16-bit stereo WAV at 44.1 kHz.
Convert/mux with ffmpeg as AAC 192 kbps.
"""
import argparse
import wave

import numpy as np

SR = 44100
NOTE = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12)


def env(n, attack=0.005, release=0.05):
    e = np.ones(n)
    a = max(1, int(attack * SR))
    r = max(1, int(release * SR))
    e[:a] = np.linspace(0, 1, a)
    e[-r:] *= np.linspace(1, 0, r)
    return e


def saw(f, n):
    t = np.arange(n) / SR
    return 2 * ((t * f) % 1.0) - 1


def add(buf, start, sig, gain=1.0):
    s = int(start * SR)
    if s >= len(buf):
        return
    e = min(len(buf), s + len(sig))
    buf[s:e] += gain * sig[: e - s]


def kick(n=int(0.25 * SR)):
    t = np.arange(n) / SR
    f = 50 + 110 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)


def snare(rng, n=int(0.2 * SR)):
    t = np.arange(n) / SR
    noise = rng.uniform(-1, 1, n) * np.exp(-t * 22)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    return 0.8 * noise + 0.4 * tone


def hat(rng, n=int(0.05 * SR)):
    x = rng.uniform(-1, 1, n)
    x = np.diff(np.concatenate([[0], x]))  # crude high-pass
    return x * np.exp(-np.arange(n) / SR * 80)


def bells(rng, n=int(0.12 * SR)):
    t = np.arange(n) / SR
    sig = np.zeros(n)
    for _ in range(5):
        f = rng.uniform(5200, 9000)
        sig += np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t * rng.uniform(30, 60))
    return sig / 5


def power_chord(root_hz, dur):
    n = int(dur * SR)
    x = saw(root_hz, n) + 0.8 * saw(root_hz * 1.4983, n) + 0.6 * saw(root_hz * 2, n)
    x = np.tanh(3.5 * x)  # overdrive
    return x * env(n, 0.004, 0.03)


def bass(f, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.tanh(2 * saw(f, n))
    return x * env(n, 0.003, 0.03)


def lead(f, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    x = np.tanh(2.2 * (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)))
    return x * env(n, 0.01, 0.06)


def glock(f, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.76 * f * t)) * np.exp(-t * 6)


# Original melody (C major): beats per note, written for this skill.
MOTIF_A = [("G", 4, 1), ("C", 5, 0.5), ("D", 5, 0.5), ("E", 5, 1), ("G", 5, 1),
           ("F", 5, 0.5), ("E", 5, 0.5), ("D", 5, 1), ("B", 4, 1), ("C", 5, 1),
           ("A", 4, 0.5), ("C", 5, 0.5), ("F", 5, 1.5), ("E", 5, 0.5), ("D", 5, 2)]
MOTIF_B = [("E", 5, 0.5), ("F", 5, 0.5), ("G", 5, 1), ("A", 5, 1), ("G", 5, 1),
           ("E", 5, 1), ("C", 5, 1), ("D", 5, 0.5), ("E", 5, 0.5), ("F", 5, 1),
           ("A", 4, 1), ("B", 4, 0.5), ("D", 5, 0.5), ("C", 5, 3)]
PROG = [("C", 2), ("G", 2), ("A", 2), ("F", 2)]  # I - V - vi - IV, one bar each


def render(bpm, seconds, seed):
    rng = np.random.default_rng(seed)
    beat = 60.0 / bpm
    bar = 4 * beat
    total = int(seconds * SR)
    drums = np.zeros(total)
    gtr = np.zeros(total)
    bas = np.zeros(total)
    mel = np.zeros(total)
    jingle = np.zeros(total)
    k, hh = kick(), None
    nbars = int(np.ceil(seconds / bar))
    intro_bars = 2
    for b in range(nbars):
        t0 = b * bar
        root, octv = PROG[b % 4]
        rh = hz(root, octv)
        # sleigh bells on every eighth, accent on beats
        for i in range(8):
            add(jingle, t0 + i * beat / 2, bells(rng), 0.9 if i % 2 == 0 else 0.5)
        # guitar: palm-muted eighths, open chord on downbeat
        for i in range(8):
            d = beat * (1.9 if i == 0 else 0.45) / (2 if i else 1)
            add(gtr, t0 + i * beat / 2, power_chord(rh * 2, d), 0.9 if i == 0 else 0.55)
        if b < intro_bars:
            add(mel, t0, glock(hz(root, 5), bar), 0.6)
            continue
        for i in range(4):
            add(drums, t0 + i * beat, k, 1.0 if i in (0, 2) else 0.0)
            if i in (1, 3):
                add(drums, t0 + i * beat, snare(rng), 0.7)
        for i in range(8):
            hh = hat(rng)
            add(drums, t0 + i * beat / 2, hh, 0.35)
        if (b - intro_bars) % 8 == 7:  # fill into next section
            for j in range(4):
                add(drums, t0 + 3 * beat + j * beat / 4, snare(rng), 0.5 + 0.1 * j)
        for i in range(8):
            add(bas, t0 + i * beat / 2, bass(rh, beat / 2 * 0.9), 0.8)
    # melody: A A B A ... after intro, one motif = 4 bars
    t = intro_bars * bar
    section = 0
    while t < seconds - 3:
        motif = MOTIF_B if section % 4 == 2 else MOTIF_A
        for name, octv, beats in motif:
            add(mel, t, lead(hz(name, octv), beats * beat * 0.95), 0.5)
            add(mel, t, glock(hz(name, octv + 1), beats * beat), 0.12)
            t += beats * beat
        section += 1

    def stereo(x, pan):
        return np.stack([x * (1 - pan), x * (1 + pan)], axis=1)

    mix = (stereo(drums, 0.0) * 0.9 + stereo(gtr, -0.35) * 0.32 + stereo(gtr, 0.35) * 0.28
           + stereo(bas, 0.0) * 0.45 + stereo(mel, 0.1) * 0.55 + stereo(jingle, 0.4) * 0.25)
    fi = int(0.5 * SR)
    fo = int(2.5 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)[:, None]
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    mix /= np.max(np.abs(mix)) + 1e-9
    return mix * 10 ** (-3 / 20)  # peak -3 dBFS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--bpm", type=float, default=132)
    ap.add_argument("--seconds", type=float, default=60)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    if not 120 <= a.bpm <= 140:
        raise SystemExit("bpm must be between 120 and 140")
    mix = render(a.bpm, a.seconds, a.seed)
    pcm = (mix * 32767).astype(np.int16)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"wrote {a.out}: {len(pcm) / SR:.2f} s, {a.bpm:g} BPM, stereo 44.1 kHz")


if __name__ == "__main__":
    main()
