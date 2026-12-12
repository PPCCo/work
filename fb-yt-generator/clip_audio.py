#!/usr/bin/env python3
"""
clip_audio.py — royalty-free procedural music + sound effects for etsy_clip.py.

Everything is synthesised from scratch (sine/noise voices, a step sequencer, side-chain pumping and a
ping-pong echo), so the track is original: no licence, no Content-ID claims, no platform music rules.
Needs numpy only.

  render_audio(path, duration, synth, events, sfx_volume)   -> stereo 16-bit WAV at 48 kHz
  python clip_audio.py pulse 15 out.wav                     -> audition a style

Styles (all tempo/key/mode overridable): pulse (TikTok-style four-on-the-floor), bright (bouncy marimba),
warm (lifestyle / Reels), smooth (strummed, friendly), calm (pads + bells, sound-off-friendly).
"""
from __future__ import annotations

import math
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
KEYS = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6,
        "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
MODES = {"major": [0, 2, 4, 5, 7, 9, 11], "minor": [0, 2, 3, 5, 7, 8, 10]}

# Patterns are 16 steps (one bar of 16th notes); 'x' = hit.
STYLES = {
    "pulse": dict(bpm=128, mode="minor", prog=[0, 5, 2, 6], kick="x...x...x...x...", clap="....x.......x...",
                  hat="..x...x...x...x.", rim="", bass="x..x..x.x..x..x.", pluck="xxxxxxxxxxxxxxxx",
                  pluck_voice="pluck", pad=0.55, duck=0.6, drums=1.0, bass_gain=0.8, pluck_gain=0.2, echo=0.25),
    "bright": dict(bpm=112, mode="major", prog=[0, 3, 4, 0], kick="x...x...x...x...", clap="....x.......x...",
                   hat="x.x.x.x.x.x.x.x.", rim="", bass="x.x...x.x.x...x.", pluck="x.x.x.xxx.x.x.xx",
                   pluck_voice="marimba", pad=0.35, duck=0.4, drums=0.85, bass_gain=0.7, pluck_gain=0.34, echo=0.3),
    "warm": dict(bpm=100, mode="major", prog=[0, 4, 5, 3], kick="x.......x.......", clap="",
                 hat="x.x.x.x.x.x.x.x.", rim="....x.......x...", bass="x.......x.......",
                 pluck="x..x..x.x...x.x.", pluck_voice="pluck", pad=0.8, duck=0.25, drums=0.6, bass_gain=0.6,
                 pluck_gain=0.3, echo=0.35, hat_gain=0.5),
    "smooth": dict(bpm=96, mode="major", prog=[0, 5, 3, 4], kick="x.....x.x.......", clap="",
                   hat="", rim="....x.......x...", bass="x.......x.......", pluck="x..x..x.x..x..x.",
                   pluck_voice="pluck", strum=True, pad=0.5, duck=0.2, drums=0.5, bass_gain=0.55,
                   pluck_gain=0.35, echo=0.3),
    "calm": dict(bpm=84, mode="major", prog=[0, 2, 5, 4], kick="x.......x.......", clap="", hat="", rim="",
                 bass="x.......x.......", pluck="", pluck_voice="pluck", bell="x...........x...", pad=1.0,
                 duck=0.1, drums=0.28, bass_gain=0.5, pluck_gain=0.2, echo=0.4),
}


# ───────────────────────────────── helpers ───────────────────────────────────

def _hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def _t(n):
    return np.arange(n, dtype=np.float64) / SR


def _lp_var(x, a):
    """One-pole low-pass with a per-sample coefficient (for sweeps)."""
    xl, al = x.tolist(), a.tolist()
    y, s = [0.0] * len(xl), 0.0
    for i in range(len(xl)):
        s += al[i] * (xl[i] - s)
        y[i] = s
    return np.asarray(y)


class Bus:
    def __init__(self, n):
        self.n = n
        self.L = np.zeros(n)
        self.R = np.zeros(n)

    def add(self, x, at, gain=1.0, pan=0.0):
        i = int(round(at * SR))
        if i >= self.n or i + len(x) <= 0:
            return
        a = max(0, -i)
        b = min(len(x), self.n - i)
        th = (pan + 1) * math.pi / 4
        seg = x[a:b] * gain * math.sqrt(2)
        self.L[i + a:i + b] += seg * math.cos(th)
        self.R[i + a:i + b] += seg * math.sin(th)

    def add_stereo(self, l, r, at, gain=1.0):
        i = int(round(at * SR))
        if i >= self.n:
            return
        b = min(len(l), self.n - i)
        self.L[i:i + b] += l[:b] * gain
        self.R[i:i + b] += r[:b] * gain


# ───────────────────────────────── voices ────────────────────────────────────

def kick():
    t = _t(int(0.42 * SR))
    ph = 2 * math.pi * (46 * t + 125 * (1 - np.exp(-32 * t)) / 32)
    return np.sin(ph) * np.exp(-t * 7.5) + 0.25 * np.sin(2 * math.pi * 1800 * t) * np.exp(-t * 400)


def clap(rng):
    t = _t(int(0.24 * SR))
    n = np.diff(rng.standard_normal(len(t)), prepend=0)
    env = np.exp(-t * 20) * 0.8
    for off in (0.0, 0.011, 0.023):
        m = t >= off
        env[m] += 0.9 * np.exp(-(t[m] - off) * 90)
    return n * env * 0.35


def hat(rng, length=0.06):
    t = _t(int(length * SR))
    n = np.diff(np.diff(rng.standard_normal(len(t)), prepend=0), prepend=0)
    return n * np.exp(-t * 75) * 0.5


def rim():
    t = _t(int(0.09 * SR))
    return (np.sin(2 * math.pi * 1150 * t) + 0.5 * np.sin(2 * math.pi * 1790 * t)) * np.exp(-t * 60) * 0.5


def bass(f, dur):
    n = int((dur + 0.12) * SR)
    t = _t(n)
    x = np.sin(2 * math.pi * f * t) + 0.28 * np.sin(4 * math.pi * f * t) + 0.08 * np.sin(6 * math.pi * f * t)
    env = np.minimum(1, t / 0.004) * np.exp(-t * 3.2)
    env *= np.clip((dur + 0.1 - t) / 0.1, 0, 1)
    return x * env


def pluck(f, dur=0.4):
    t = _t(int(dur * SR))
    x = np.zeros_like(t)
    for k in range(1, 7):
        x += np.sin(2 * math.pi * f * k * t) * np.exp(-t * (5 + 2.2 * k)) / k ** 1.15
    return x * np.minimum(1, t / 0.002) * 0.9


def marimba(f, dur=0.35):
    t = _t(int(dur * SR))
    x = np.sin(2 * math.pi * f * t) * np.exp(-t * 7) + 0.3 * np.sin(2 * math.pi * f * 3.99 * t) * np.exp(-t * 30)
    return x * np.minimum(1, t / 0.001)


def bell(f, dur=1.6):
    t = _t(int(dur * SR))
    x = (np.sin(2 * math.pi * f * t) + 0.45 * np.sin(2 * math.pi * f * 2.76 * t) * np.exp(-t * 3)
         + 0.2 * np.sin(2 * math.pi * f * 5.4 * t) * np.exp(-t * 6))
    return x * np.exp(-t * 2.4) * np.minimum(1, t / 0.002) * 0.6


def pad(freqs, dur):
    n = int((dur + 0.3) * SR)
    t = _t(n)
    L, R = np.zeros(n), np.zeros(n)
    for f in freqs:
        for det_l, det_r in ((0.997, 1.0), (1.0, 1.003)):
            for k, amp in ((1, 1.0), (2, 0.3), (3, 0.12)):
                L += amp * np.sin(2 * math.pi * f * det_l * k * t + k)
                R += amp * np.sin(2 * math.pi * f * det_r * k * t + 2 * k)
    env = np.minimum(1, t / 0.22) * np.clip((dur + 0.28 - t) / 0.28, 0, 1)
    s = 1.0 / (len(freqs) * 2.2)
    return L * env * s, R * env * s


# ───────────────────────────────── sfx ───────────────────────────────────────

def sfx_whoosh(rng, dur=0.5, **_):
    n = int(dur * SR)
    u = np.linspace(0, 1, n)
    outs = []
    for _ in range(2):  # decorrelated L/R = wide
        x = rng.standard_normal(n)
        a = 0.015 + 0.5 * np.sin(np.pi * u ** 0.9) ** 2
        y = _lp_var(x, a)
        y -= _lp_var(y, np.full(n, 0.012))  # remove rumble
        outs.append(y * np.sin(np.pi * u ** 0.8) ** 2)
    m = max(1e-9, max(np.abs(outs[0]).max(), np.abs(outs[1]).max()))
    return outs[0] / m * 0.8, outs[1] / m * 0.8


def sfx_pop(rng=None, **_):
    t = _t(int(0.2 * SR))
    ph = 2 * math.pi * (230 * t + 900 * (1 - np.exp(-20 * t)) / 20)
    return (np.sin(ph) * np.exp(-t * 20) + 0.25 * np.sin(2 * ph) * np.exp(-t * 40)) * 0.9


def sfx_tick(rng, **_):
    t = _t(int(0.07 * SR))
    return (np.sin(2 * math.pi * 2300 * t) * 0.5 + np.diff(rng.standard_normal(len(t)), prepend=0) * 0.1) * np.exp(-t * 110)


def sfx_ding(rng=None, **_):
    n = int(1.9 * SR)
    out = np.zeros(n)
    for i, f in enumerate((1318.5, 1661.2, 1975.5)):
        b = bell(f, 1.7) * (0.7 - 0.1 * i)
        o = int(i * 0.075 * SR)
        out[o:o + len(b)] += b[:n - o]
    return out * 0.8


def sfx_impact(rng, **_):
    n = int(1.5 * SR)
    t = _t(n)
    sub = np.sin(2 * math.pi * (38 * t + 90 * (1 - np.exp(-7 * t)) / 7)) * np.exp(-t * 3.3)
    boom = _lp_var(rng.standard_normal(n), np.full(n, 0.06)) * np.exp(-t * 5) * 2.2
    crack = np.diff(rng.standard_normal(n), prepend=0) * np.exp(-t * 45) * 0.25
    return sub * 0.95 + boom * 0.5 + crack


def sfx_riser(rng, dur=1.2, **_):
    n = int(dur * SR)
    u = np.linspace(0, 1, n)
    nz = _lp_var(rng.standard_normal(n), 0.01 + 0.6 * u ** 2)
    tone = np.sin(2 * math.pi * np.cumsum(180 + 1500 * u ** 2) / SR) * 0.12
    return (nz * 2.2 + tone) * u ** 2.2 * 0.8


SFX = {"whoosh": sfx_whoosh, "pop": sfx_pop, "tick": sfx_tick, "ding": sfx_ding, "impact": sfx_impact,
       "riser": sfx_riser}
SFX_LEAD = {"whoosh": 0.14, "riser": 0.0, "impact": 0.0, "pop": 0.0, "tick": 0.0, "ding": 0.0}
SFX_GAIN = {"whoosh": 0.55, "pop": 0.5, "tick": 0.35, "ding": 0.55, "impact": 0.9, "riser": 0.45}


# ───────────────────────────────── music ─────────────────────────────────────

def render_music(duration, synth: dict):
    style = synth.get("style", "pulse")
    if style not in STYLES:
        raise ValueError(f"unknown audio style {style!r}; choose from {', '.join(STYLES)}")
    st = dict(STYLES[style])
    for k in ("bpm", "mode", "prog"):
        if synth.get(k) is not None:
            st[k] = synth[k]
    if st["mode"] not in MODES:
        raise ValueError("audio synth mode must be major or minor")
    key = synth.get("key", "A")
    if key not in KEYS:
        raise ValueError(f"unknown key {key!r}; use one of {', '.join(KEYS)}")
    rng = np.random.default_rng(int(synth.get("seed", 1)))
    n = int(duration * SR)
    step = 60.0 / float(st["bpm"]) / 4
    drums, music = Bus(n), Bus(n)
    root = 36 + KEYS[key]
    scale = MODES[st["mode"]]

    def note(d):
        o, i = divmod(d, 7)
        return root + scale[i] + 12 * o

    kicks = []
    kk, cl, ht, rm = kick(), None, None, rim()
    bars = int(math.ceil(duration / (16 * step))) + 1
    drum_g = float(st["drums"]) * float(synth.get("drum-volume", 1.0))
    for bar in range(bars):
        t0 = bar * 16 * step
        deg = st["prog"][bar % len(st["prog"])]
        chord = [note(deg + k) + 24 for k in (0, 2, 4)]
        if t0 < duration:
            l, r = pad([_hz(m) for m in chord], 16 * step)
            music.add_stereo(l, r, t0, st["pad"] * 0.55)
        for s in range(16):
            ts = t0 + s * step
            if ts >= duration:
                break
            if st["kick"][s] == "x":
                drums.add(kk, ts, 0.95 * drum_g)
                kicks.append(ts)
            if st["clap"] and st["clap"][s] == "x":
                drums.add(clap(rng), ts, 0.5 * drum_g, pan=0.1)
            if st["hat"] and st["hat"][s] == "x":
                drums.add(hat(rng), ts, 0.3 * drum_g * st.get("hat_gain", 1.0), pan=0.25 if s % 4 == 2 else -0.15)
            if st["rim"] and st["rim"][s] == "x":
                drums.add(rm, ts, 0.5 * drum_g, pan=-0.2)
            if st["bass"][s] == "x":
                m = note(deg) + (12 if (s % 8 == 7 and style in ("pulse", "bright")) else 0)
                music.add(bass(_hz(m), step * 1.8), ts, st["bass_gain"] * 0.7)
            if st["pluck"] and st["pluck"][s] == "x":
                tone = [chord[0], chord[1], chord[2], chord[1] + 12][(s // (1 if style == "pulse" else 2)) % 4] + 12
                v = marimba if st["pluck_voice"] == "marimba" else pluck
                music.add(v(_hz(tone), 0.3), ts, st["pluck_gain"], pan=(-0.35 if s % 4 < 2 else 0.35))
                if st.get("strum") and s % 8 == 0:
                    for j, m in enumerate(chord):
                        music.add(pluck(_hz(m + 12), 0.9), ts + j * 0.018, st["pluck_gain"] * 0.8, pan=0.0)
            if st.get("bell") and st["bell"][s] == "x":
                music.add(bell(_hz(chord[(bar + s) % 3] + 24), 1.8), ts, 0.28, pan=0.3 if bar % 2 else -0.3)

    # echo (ping-pong, dotted-8th) on the musical bus
    d = int(round(step * 3 * SR))
    for gain, mult in ((0.55, 1), (0.25, 2)):
        o = d * mult
        if o < n:
            sl, sr = music.L.copy(), music.R.copy()
            music.L[o:] += float(st["echo"]) * gain * sr[:n - o]
            music.R[o:] += float(st["echo"]) * gain * sl[:n - o]
    # side-chain pump
    duck = np.ones(n)
    m = int(0.28 * SR)
    curve = 1 - float(st["duck"]) * np.exp(-_t(m) * 9)
    for kt in kicks:
        i = int(kt * SR)
        seg = min(m, n - i)
        if seg > 0:
            duck[i:i + seg] = np.minimum(duck[i:i + seg], curve[:seg])
    mg = float(synth.get("music-volume", 1.0))
    L = drums.L + music.L * duck * mg
    R = drums.R + music.R * duck * mg
    return L, R


# ───────────────────────────────── entry points ──────────────────────────────

def render_audio(path, duration, synth=None, events=None, sfx_volume=0.8, with_music=True, sr_out=48000):
    """Write a stereo 16-bit WAV (48 kHz). `events`: [{'at': seconds, 'type': kind, 'dur': optional}]."""
    synth = dict(synth or {})
    n = int(duration * SR)
    if with_music:
        L, R = render_music(duration, synth)
        pk = max(np.abs(L).max(), np.abs(R).max(), 1e-9)
        L, R = L / pk * 0.7, R / pk * 0.7
    else:
        L, R = np.zeros(n), np.zeros(n)
    sfx = Bus(n)
    rng = np.random.default_rng(int(synth.get("seed", 1)) + 99)
    ev = list(events or [])
    if with_music and synth.get("intro-impact", True):
        ev.append({"at": 0.0, "type": "impact"})
    if with_music and synth.get("end-ding", True):
        ev.append({"at": max(0.0, duration - float(synth.get("end-ding-before", 3.2))), "type": "ding"})
    for e in ev:
        kind = e["type"]
        if kind not in SFX:
            raise ValueError(f"unknown sfx type {kind!r}; choose from {', '.join(SFX)}")
        at = float(e["at"]) - SFX_LEAD.get(kind, 0.0)
        out = SFX[kind](rng, **({"dur": e["dur"]} if "dur" in e else {}))
        g = SFX_GAIN.get(kind, 0.5) * float(e.get("gain", 1.0))
        if isinstance(out, tuple):
            sfx.add_stereo(out[0], out[1], max(0.0, at), g)
        else:
            sfx.add(out, at, g, pan=float(e.get("pan", 0.0)))
    L = L + sfx.L * float(sfx_volume)
    R = R + sfx.R * float(sfx_volume)
    L, R = np.tanh(L * 1.15), np.tanh(R * 1.15)  # soft limiter (never exceeds ±1)
    fade = int(0.004 * SR)
    L[:fade] *= np.linspace(0, 1, fade)
    R[:fade] *= np.linspace(0, 1, fade)
    pcm = (np.stack([L, R], 1) * 32767 * 0.89).clip(-32768, 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return Path(path)


if __name__ == "__main__":
    st = sys.argv[1] if len(sys.argv) > 1 else "pulse"
    dur = float(sys.argv[2]) if len(sys.argv) > 2 else 15
    out = sys.argv[3] if len(sys.argv) > 3 else f"{st}.wav"
    render_audio(out, dur, {"style": st}, [{"at": 1.0, "type": "whoosh"}, {"at": 1.4, "type": "pop"},
                                           {"at": 2.0, "type": "tick"}, {"at": dur - 3.6, "type": "riser", "dur": 1.2}])
    print(out)
