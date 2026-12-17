#!/usr/bin/env python3
"""Royalty-free music generated for each trend reel (for YouTube Shorts; Instagram gets the trending song in the app).

usage: reel_music.py <project_id> [date ...]
Reads config/reels_plan.yml; for every plan entry of the project whose video reports/<p>/reel/trend-<date>.mp4 exists,
writes reports/<p>/reel/trend-<date>.m4a: an original track at the SAME BPM as the edit (so cuts land on the beat),
always different (key, chord progression, instruments, drum pattern seeded by the date). The server muxes it into
trend-<date>-yt.mp4 when it is needed. Nothing here is sampled: everything is synthesised, so there is no licence question.
"""
import hashlib, json, pathlib, subprocess, sys, wave
import numpy as np
import yaml

SR = 44100
NOTE = lambda m: 440.0 * 2 ** ((m - 69) / 12)
PROGS = [[0, 5, 3, 4], [0, 3, 4, 4], [0, 4, 5, 3], [5, 3, 0, 4], [0, 5, 1, 4], [0, 2, 5, 4], [3, 4, 0, 0], [0, 4, 3, 4]]
MAJ = [0, 2, 4, 5, 7, 9, 11]; MIN = [0, 2, 3, 5, 7, 8, 10]


def dur_of(mp4):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(mp4)], capture_output=True, text=True).stdout
    return float(json.loads(out)["format"]["duration"])


def adsr(n, a, d, s, r):
    e = np.full(n, s, np.float32)
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na = min(na, n); e[:na] = np.linspace(0, 1, na, endpoint=False)
    nd = min(nd, n - na); e[na:na + nd] = np.linspace(1, s, nd, endpoint=False)
    if nr and n > nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def osc(f, n, kind, rng):
    t = np.arange(n) / SR
    if kind == "sine":
        return np.sin(2 * np.pi * f * t)
    if kind == "warm":      # soft saw: few decaying harmonics
        return sum(np.sin(2 * np.pi * f * k * t + rng.uniform(0, 6)) / k ** 1.4 for k in range(1, 7))
    if kind == "bell":
        return np.sin(2 * np.pi * f * t + 1.8 * np.sin(2 * np.pi * f * 3.5 * t) * np.exp(-t * 3))
    if kind == "organ":
        return np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * np.sin(6 * np.pi * f * t)
    return np.sin(2 * np.pi * f * t)


def lowpass(x, a=0.08):
    y = np.empty_like(x); acc = 0.0
    # one-pole filter, vectorised in blocks via cumulative trick is overkill; a short FIR is enough here
    k = int(1 / a); ker = np.ones(k) / k
    return np.convolve(x, ker, mode="same")


def track(seconds, bpm, seed):
    rng = np.random.default_rng(seed)
    n = int(seconds * SR); L = np.zeros(n, np.float32); R = np.zeros(n, np.float32)
    beat = 60.0 / bpm; bar = 4 * beat
    root = 45 + int(rng.integers(0, 12))           # A2..G#3
    scale = MAJ if rng.random() < 0.55 else MIN
    prog = PROGS[int(rng.integers(0, len(PROGS)))]
    pad_kind = ["warm", "organ", "sine"][int(rng.integers(0, 3))]
    lead_kind = ["bell", "sine", "warm"][int(rng.integers(0, 3))]
    pattern = int(rng.integers(0, 4))               # drum pattern
    swing = rng.uniform(0, 0.08)
    bars = int(np.ceil(seconds / bar)) + 1

    def chord(deg):
        return [root + 12 + scale[(deg + i) % 7] + 12 * ((deg + i) // 7) for i in (0, 2, 4)]

    for b in range(bars):
        s0 = int(b * bar * SR)
        if s0 >= n:
            break
        deg = prog[b % 4]; ln = min(int(bar * SR) + int(0.4 * SR), n - s0)
        # pad
        for i, m in enumerate(chord(deg) + [chord(deg)[0] + 12]):
            v = osc(NOTE(m) * (1 + rng.uniform(-0.002, 0.002)), ln, pad_kind, rng) * adsr(ln, 0.25, 0.4, 0.7, 0.35) * 0.09
            pan = 0.35 + 0.3 * (i % 2)
            L[s0:s0 + ln] += v * (1 - pan); R[s0:s0 + ln] += v * pan
        # bass: root on 1 and 3 (and an 8th pickup sometimes)
        for k, off in enumerate((0, 2) if pattern != 3 else (0, 1.5, 2, 3.5)):
            p0 = s0 + int(off * beat * SR); pl = min(int(beat * 0.9 * SR), n - p0)
            if pl <= 0:
                continue
            v = osc(NOTE(root + scale[deg % 7] - 12 * (scale[deg % 7] > 6)), pl, "sine", rng) * adsr(pl, 0.005, 0.15, 0.6, 0.08) * 0.32
            L[p0:p0 + pl] += v; R[p0:p0 + pl] += v
        # lead: a short motif from the chord tones, every other bar
        if b % 2 == 1:
            notes = chord(deg); motif = [notes[int(rng.integers(0, 3))] + 12 for _ in range(int(rng.integers(3, 6)))]
            for j, m in enumerate(motif):
                p0 = s0 + int((j * (4 / len(motif))) * beat * SR); pl = min(int(beat * 0.8 * SR), n - p0)
                if pl <= 0:
                    continue
                v = osc(NOTE(m), pl, lead_kind, rng) * adsr(pl, 0.01, 0.25, 0.25, 0.2) * 0.07
                L[p0:p0 + pl] += v * 0.6; R[p0:p0 + pl] += v
    # drums
    hits = int(seconds / beat) + 2
    for k in range(hits):
        t0 = k * beat
        kick_on = pattern in (0, 2) or k % 2 == 0
        if kick_on:
            p0 = int(t0 * SR); pl = min(int(0.35 * SR), n - p0)
            if pl > 0:
                tt = np.arange(pl) / SR
                v = np.sin(2 * np.pi * (48 + 80 * np.exp(-tt * 28)) * tt) * np.exp(-tt * 8) * (0.55 if k % 4 == 0 else 0.42)
                L[p0:p0 + pl] += v; R[p0:p0 + pl] += v
        if k % 2 == 1 and bpm >= 85:   # snap/clap on 2 and 4
            p0 = int(t0 * SR); pl = min(int(0.18 * SR), n - p0)
            if pl > 0:
                v = lowpass(rng.normal(0, 1, pl), 0.25) * np.exp(-np.arange(pl) / SR * 22) * 0.22
                L[p0:p0 + pl] += v; R[p0:p0 + pl] += v
        for h in ((0.5,) if pattern != 2 else (0.25, 0.5, 0.75)):
            p0 = int((t0 + h * beat + (swing * beat if h == 0.5 else 0)) * SR); pl = min(int(0.04 * SR), n - p0)
            if pl > 0:
                v = rng.normal(0, 1, pl) * np.exp(-np.arange(pl) / SR * 120) * 0.05
                v = v - lowpass(v, 0.5)
                L[p0:p0 + pl] += v * 0.8; R[p0:p0 + pl] += v
    env = np.clip(np.arange(n) / SR / 0.6, 0, 1) * np.clip((seconds - np.arange(n) / SR) / 1.2, 0, 1)
    L *= env; R *= env
    # soft clip + normalise to -1 dBFS peak
    L, R = np.tanh(L * 1.2), np.tanh(R * 1.2)
    pk = max(np.abs(L).max(), np.abs(R).max(), 1e-9); L, R = L / pk * 0.89, R / pk * 0.89
    return L, R


def write(path, L, R):
    wav = str(path)[:-4] + ".wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        x = np.empty(len(L) * 2, np.int16); x[0::2] = (L * 32767).astype(np.int16); x[1::2] = (R * 32767).astype(np.int16)
        w.writeframes(x.tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-14:TP=-1.0:LRA=9", "-ar", "44100",
                    "-c:a", "aac", "-b:a", "192k", str(path)], check=True)
    pathlib.Path(wav).unlink()


def main():
    pid = sys.argv[1]; only = set(sys.argv[2:])
    for r in yaml.safe_load(open("config/reels_plan.yml"))["reels"]:
        d = str(r["date"])
        if r["project"] != pid or (only and d not in only):
            continue
        mp4 = pathlib.Path(f"reports/{pid}/reel/trend-{d}.mp4")
        if not mp4.exists():
            continue
        seed = int(hashlib.sha1(f"{pid}{d}".encode()).hexdigest()[:8], 16)
        L, R = track(dur_of(mp4), float(r["bpm"]), seed)
        write(mp4.with_suffix(".m4a"), L, R)
        print("music", mp4.with_suffix(".m4a"))


if __name__ == "__main__":
    main()
