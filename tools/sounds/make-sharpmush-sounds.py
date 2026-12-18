#!/usr/bin/env python3
"""Builds the sounds of sounds-sharpmush-notifications from code: python3 tools/sounds/make-sharpmush-sounds.py

Needs numpy and ffmpeg (with libvorbis). Every sound is synthesized here, so the output is ours to release (CC0).
The shapes follow what popular notification sounds share: notes between 700 Hz and 2.7 kHz, an instant attack, a
decay to -20 dB within 150 to 400 ms, rising intervals (a fourth, a major third, a fifth) for something arriving,
falling ones for something leaving, and a total length under 1.5 s.
"""
import os, subprocess, sys, tempfile, wave
import numpy as np

SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sounds-sharpmush-notifications", "sounds")


def t(seconds):
	return np.arange(int(SR * seconds)) / SR


def note(hz):
	"""A pitch by name: note('C6')."""
	names = {"C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2}
	name, octave = hz[:-1], int(hz[-1])
	return 440.0 * 2 ** ((names[name] + 12 * (octave - 4)) / 12)


def decay(n, tau, attack=0.002):
	x = np.arange(n) / SR
	return np.minimum(x / attack, 1.0) * np.exp(-x / tau)


def mallet(hz, length, tau, partials=((1, 1.0), (3.9, 0.25), (9.2, 0.06))):
	"""A struck bar: inharmonic partials, the higher ones dying faster (marimba / glass)."""
	x = t(length)
	y = sum(a * np.sin(2 * np.pi * hz * r * x) * decay(len(x), tau / r ** 0.7) for r, a in partials)
	return y


def bell(hz, length, tau):
	return mallet(hz, length, tau, ((1, 1.0), (2.0, 0.5), (2.76, 0.35), (5.4, 0.12), (8.9, 0.05)))


def sine_tone(hz, length, tau, harmonic=0.15):
	x = t(length)
	return (np.sin(2 * np.pi * hz * x) + harmonic * np.sin(4 * np.pi * hz * x)) * decay(len(x), tau)


def sweep(f0, f1, length, tau, curve=1.0, attack=0.003):
	x = t(length)
	k = (x / length) ** curve
	freq = f0 * (f1 / f0) ** k
	phase = 2 * np.pi * np.cumsum(freq) / SR
	return np.sin(phase) * decay(len(x), tau, attack)


def pluck(hz, length, damping=0.996, seed=1):
	"""Karplus-Strong string."""
	rng = np.random.default_rng(seed)
	period = int(SR / hz)
	buf = rng.uniform(-1, 1, period)
	out = np.zeros(int(SR * length))
	for i in range(len(out)):
		out[i] = buf[i % period]
		buf[i % period] = damping * 0.5 * (buf[i % period] + buf[(i + 1) % period])
	return highpass(out) * decay(len(out), 0.35, 0.001)


def ends(sig, ms=12):
	"""Fades a part's last milliseconds, so a part cut before its decay is over doesn't click."""
	sig = sig.copy()
	n = min(len(sig), int(SR * ms / 1000))
	sig[-n:] *= np.cos(np.linspace(0, np.pi / 2, n)) ** 2
	return sig


def highpass(y, hz=150):
	"""One-pole high-pass: takes away the rumble and offset a noise burst leaves (the pluck's)."""
	a = np.exp(-2 * np.pi * hz / SR)
	out = np.zeros_like(y)
	prev_x = prev_y = 0.0
	for i, v in enumerate(y):
		prev_y = a * (prev_y + v - prev_x)
		prev_x = v
		out[i] = prev_y
	return out


def place(parts, length):
	"""Mixes (start seconds, signal, gain) parts into one track."""
	y = np.zeros(int(SR * length))
	for start, sig, gain in parts:
		s = int(SR * start)
		e = min(len(y), s + len(sig))
		y[s:e] += gain * ends(sig[: e - s])
	return y


def room(y, mix=0.12):
	"""A small, short reverb: a few damped feedback delays, so the tones sit in a space instead of a void."""
	tail = np.zeros(len(y) + int(SR * 0.25))
	tail[: len(y)] = y
	wet = np.zeros_like(tail)
	for ms, fb in ((29.7, 0.55), (37.1, 0.5), (41.1, 0.45), (43.7, 0.4)):
		d = int(SR * ms / 1000)
		buf = tail.copy()
		for i in range(d, len(buf)):
			buf[i] += fb * buf[i - d]
		wet += buf
	wet *= decay(len(wet), 0.18, 0.0001) / 4
	out = tail + mix * (wet - tail)
	return out


def finish(y):
	y = room(ends(y))
	# trim the silence at the end and fade the last 20 ms
	level = np.abs(y)
	last = np.where(level > 10 ** (-60 / 20) * level.max())[0][-1] + 1
	y = y[:last]
	fade = min(len(y), int(SR * 0.02))
	y[-fade:] *= np.linspace(1, 0, fade)
	return y / np.abs(y).max() * 10 ** (-1 / 20)


SOUNDS = {
	# Two notes up a fourth (G5, C6), struck bars: the plainest "something arrived".
	"arrive": lambda: place([(0, mallet(note("G5"), 0.8, 0.22), 1), (0.11, mallet(note("C6"), 1.0, 0.3), 1)], 1.2),
	# One glass bar, high and short.
	"glass-ping": lambda: mallet(note("A6"), 0.9, 0.25, ((1, 1.0), (2.76, 0.3), (5.4, 0.1))),
	# C6, E6, G6 quickly, a small fanfare for good news.
	"triad": lambda: place([(0.0, sine_tone(note("C6"), 0.5, 0.12), 0.8), (0.07, sine_tone(note("E6"), 0.5, 0.12), 0.8),
							 (0.14, sine_tone(note("G6"), 0.8, 0.22), 1)], 1.0),
	# Two soft knocks on wood.
	"knock": lambda: place([(0, mallet(620, 0.2, 0.025, ((1, 1), (2.3, 0.4), (4.1, 0.15))), 1),
							(0.13, mallet(560, 0.2, 0.03, ((1, 1), (2.3, 0.4), (4.1, 0.15))), 0.8)], 0.45),
	# A water drop: a sine that bends up fast.
	"droplet": lambda: sweep(500, 1500, 0.09, 0.03, 0.6),
	# Two small bird chirps (quick rising sweeps with a warble).
	"chirp": lambda: place([(0, sweep(3000, 4600, 0.06, 0.03, attack=0.008), 1), (0.09, sweep(3300, 5000, 0.07, 0.035, attack=0.008), 0.85)], 0.25),
	# Two notes down a fourth (E6, B5): something sent or leaving.
	"sent": lambda: place([(0, mallet(note("E6"), 0.6, 0.15), 1), (0.09, mallet(note("B5"), 0.8, 0.22), 0.9)], 0.9),
	# A small bell with its inharmonic shimmer, ringing longer.
	"bell": lambda: bell(note("E6"), 1.4, 0.4),
	# A bubble: a sine that falls fast.
	"bubble": lambda: sweep(950, 320, 0.08, 0.03, 0.5),
	# A plucked string up a fourth (D6, G6).
	"pluck": lambda: place([(0, pluck(note("D6"), 0.6, 0.994, 1), 0.9), (0.1, pluck(note("G6"), 0.8, 0.995, 2), 1)], 0.9),
}


def write(name, y):
	os.makedirs(OUT, exist_ok=True)
	with tempfile.TemporaryDirectory() as tmp:
		path = os.path.join(tmp, name + ".wav")
		with wave.open(path, "wb") as w:
			w.setnchannels(1)
			w.setsampwidth(2)
			w.setframerate(SR)
			w.writeframes((y * 32767).astype("<i2").tobytes())
		subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-c:a", "libvorbis", "-q:a", "6",
						"-map_metadata", "-1", "-fflags", "+bitexact", os.path.join(OUT, name + ".ogg")], check=True)


if __name__ == "__main__":
	for name, make in SOUNDS.items():
		y = finish(make())
		write(name, y)
		print(f"{name}: {len(y) / SR:.2f} s")
