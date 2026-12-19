#!/usr/bin/env python3
"""Builds the sounds of sounds-sharpmush-notifications and sounds-sharpie from code:
python3 tools/sounds/make-sharpmush-sounds.py

Needs numpy and ffmpeg (with libvorbis). Every sound is synthesized here, so the output is ours to release (CC0).
The shapes follow what popular notification sounds share: notes between 700 Hz and 2.7 kHz, an instant attack, a
decay to -20 dB within 150 to 400 ms, rising intervals (a fourth, a major third, a fifth) for something arriving,
falling ones for something leaving, and a total length under 1.5 s. Sharpie the cat (CAT_SOUNDS) comes from a small
source-filter voice further down.
"""
import os, subprocess, sys, tempfile, wave
import numpy as np

SR = 44100
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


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


# Sharpie, the SharpMUSH cat. A small source-filter voice: a pitch contour drives a glottal buzz (harmonics falling
# off with frequency, plus a little breath), and three resonators that move like a mouth opening and closing shape it
# into vowels. A meow is "i" opening to "a" and closing to "u" while the pitch rises and falls.

def curve(points, n):
	"""A value that moves through (position 0..1, value) points over n samples."""
	pos, val = zip(*points)
	return np.interp(np.linspace(0, 1, n), pos, val)


def resonate(x, freq, bw):
	"""A two-pole resonator whose centre (freq, per sample) moves: one formant of the mouth."""
	r = np.exp(-np.pi * bw / SR)
	c = 2 * r * np.cos(2 * np.pi * freq / SR)
	r2 = r * r
	y = np.zeros_like(x)
	y1 = y2 = 0.0
	for i in range(len(x)):
		v = x[i] + c[i] * y1 - r2 * y2
		y[i] = v
		y2, y1 = y1, v
	return y * (1 - r)


def lowpass(y, hz):
	"""Two one-pole low-passes in a row (12 dB an octave): a cat's voice has little above 5 kHz."""
	a = np.exp(-2 * np.pi * hz / SR)
	for _ in range(2):
		out = np.zeros_like(y)
		prev = 0.0
		for i, v in enumerate(y):
			prev = (1 - a) * v + a * prev
			out[i] = prev
		y = out
	return y


def voice(length, pitch, f1, f2, amp, breath=0.06, trill=None, vibrato=5.5, seed=3, bright=9000):
	n = int(SR * length)
	f0 = curve(pitch, n) * (1 + 0.012 * np.sin(2 * np.pi * vibrato * np.arange(n) / SR))
	phase = 2 * np.pi * np.cumsum(f0) / SR
	src = np.zeros(n)
	for k in range(1, int(16000 / f0.max()) + 1):
		src += np.sin(k * phase) / k ** 1.2
	src += breath * np.random.default_rng(seed).standard_normal(n) * 4
	y = (resonate(src, curve(f1, n), 90) * 1.0 + resonate(src, curve(f2, n), 130) * 0.9
		 + resonate(src, np.full(n, 3400.0), 260) * 0.55 + resonate(src, np.full(n, 4800.0), 400) * 0.3)
	env = curve(amp, n)
	if trill is not None:
		# the rolled "rr" of a trill: the voice opens and closes trill[0] times a second while trill[1] (0..1) is set
		depth = curve(trill[1], n)
		env = env * (1 - depth * 0.5 * (1 + np.cos(2 * np.pi * trill[0] * np.arange(n) / SR)))
	return highpass(lowpass(y * env, bright), 60 if f0.max() < 100 else 120)


def click(hz, length=0.012):
	"""The tick of teeth or a jaw: a single impulse ringing briefly through a wide resonator."""
	x = np.zeros(int(SR * length))
	x[0] = 1.0
	return resonate(x, np.full(len(x), float(hz)), 900) * 40


# What real meows look like, measured from six well-rated CC0 recordings on Freesound (110011, 333916, 362652,
# 412017, 436541, 448084): a fundamental around 600 to 650 Hz (a kitten 900 to 1100) that rises a little and falls,
# and nearly all the sound in the first three or four harmonics. While the mouth opens the second harmonic leads (the
# "a"); as it closes the fundamental takes over (the "ow"). A voice with many strong harmonics reads as a person
# saying "meow", so a meow here is built harmonic by harmonic instead of filtered from a buzz.
MEOW_START = (-6, -2, -5, -12, -20, -28)
MEOW_OPEN = (-7, 0, -6, -14, -25, -35)
MEOW_CLOSE = (0, -9, -15, -28, -35, -45)


def drift(n, seed, cents=12, rate=9):
	"""The small, slow wander of a living voice's pitch, as a factor around 1."""
	rng = np.random.default_rng(seed)
	points = rng.standard_normal(int(n / SR * rate) + 2)
	return 2 ** (np.interp(np.linspace(0, len(points) - 1, n), np.arange(len(points)), points) * cents / 1200)


def meow(length, pitch, shapes, amp, trill=None, breath=0.02, seed=5):
	"""Additive meow: a pitch contour, harmonic levels (dB) that move through shapes [(position, levels)], a loudness
	contour, an optional rolled trill (rate, depth contour), and a breath of noise kept 30 dB down."""
	n = int(SR * length)
	f0 = curve(pitch, n) * drift(n, seed) * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * np.arange(n) / SR))
	phase = 2 * np.pi * np.cumsum(f0) / SR
	y = np.zeros(n)
	for k in range(len(shapes[0][1])):
		level = curve([(pos, levels[k]) for pos, levels in shapes], n)
		y += 10 ** (level / 20) * np.sin((k + 1) * phase)
	env = curve(amp, n)
	if trill is not None:
		depth = curve(trill[1], n)
		env = env * (1 - depth * 0.5 * (1 + np.cos(2 * np.pi * trill[0] * np.arange(n) / SR)))
	noise = resonate(np.random.default_rng(seed + 100).standard_normal(n), 2.2 * f0, 400)
	y = y + breath * noise / (np.abs(noise).max() + 1e-9)
	return y * env


def rattle(i, length=0.095):
	"""One "ek" of a chatter, after CC0 recordings of cats chattering at birds on Freesound (568242, 850108, 850110):
	a fast, uneven train of clicks (the jaw, about 110 a second), each ringing a few milliseconds in bands near 1.8 and
	3 kHz, here over a tiny meow (up and down around 900 Hz) that carries it."""
	rng = np.random.default_rng(60 + i)
	n = int(SR * length)
	pulses = np.zeros(n)
	pos = 0.0
	while pos < length:
		pulses[int(pos * SR)] = rng.uniform(0.5, 1.0)
		pos += 1 / (110 * rng.uniform(0.75, 1.3))
	pulses = lowpass(pulses, 3500)
	y = resonate(pulses, np.full(n, 1800.0 + 80 * (i % 3)), 300) + resonate(pulses, np.full(n, 3000.0), 450) * 0.6
	y = y / (np.abs(y).max() + 1e-9)
	mew = meow(length, [(0, 820 + 30 * (i % 3)), (0.4, 960), (1, 780)], [(0, MEOW_START), (0.45, MEOW_OPEN), (1, MEOW_CLOSE)],
		[(0, 1), (1, 1)], breath=0, seed=70 + i)
	env = curve([(0, 0), (0.15, 1), (0.6, 0.9), (1, 0)], n)
	return highpass((0.35 * y + mew) * env, 400)


def ek(i):
	"""One "ek" of a chatter: a high, quick downward chirp of about 70 ms with a breath under it, opened by the small
	click of the jaw. Measured from CC0 recordings of cats chattering on Freesound (850103, 850108, 850110)."""
	chirp = meow(0.07, [(0, 1450 + 40 * (i % 3)), (1, 1150)], [(0, (0, -5, -14, -24)), (1, (0, -8, -18, -28))],
		[(0, 0), (0.1, 1), (0.55, 0.8), (1, 0)], breath=0.12, seed=40 + i)
	return place([(0, click(3200), 0.015), (0.001, chirp, 1)], 0.08)


CAT_SOUNDS = {
	# A meow that starts with a chirp: a short rolled "mrr" opening into the meow.
	"sharpie-chirp-meow": lambda: meow(0.62, [(0, 540), (0.3, 620), (0.55, 660), (1, 560)],
		[(0, (0, -8, -14, -24, -30, -40)), (0.3, MEOW_START), (0.55, MEOW_OPEN), (1, MEOW_CLOSE)],
		[(0, 0), (0.05, 0.6), (0.3, 0.75), (0.5, 1), (0.8, 0.5), (1, 0)], trill=(28, [(0, 1), (0.25, 1), (0.33, 0), (1, 0)])),
	# A plain meow, the shape of the recordings: up a little, open, then closing slowly.
	"sharpie-meow": lambda: meow(0.8, [(0, 560), (0.3, 640), (0.6, 630), (1, 580)],
		[(0, MEOW_START), (0.45, MEOW_OPEN), (1, MEOW_CLOSE)], [(0, 0), (0.12, 0.6), (0.4, 1), (0.7, 0.55), (1, 0)]),
	# The chatter at birds through a window: each "ek" a tiny meow rattled by the jaw's clicks (about 110 a second,
	# uneven), six of them in half a second.
	"sharpie-chatter": lambda: place([(i * 0.085 + 0.006 * (i % 2), rattle(i, 0.06), gain) for i, gain in
		enumerate([0.8, 0.95, 1, 0.95, 0.9, 0.8])], 0.6),
	# Five quick, high squeaks, five a second.
	"sharpie-squeaker": lambda: place([(start, ek(i), gain) for i, (start, gain) in
		enumerate([(0, 0.8), (0.19, 1), (0.37, 0.95), (0.56, 0.9), (0.74, 0.75)])], 0.85),
	# A kitten's mew: high and short.
	"sharpie-mew": lambda: meow(0.4, [(0, 950), (0.35, 1150), (1, 880)],
		[(0, MEOW_START), (0.4, MEOW_OPEN), (1, MEOW_CLOSE)], [(0, 0), (0.1, 0.8), (0.4, 1), (1, 0)], seed=7),
	# A trill that asks: "brrp?", rolled all the way and rising at the end, through the buzz-and-mouth voice above.
	"sharpie-trill": lambda: voice(0.42, [(0, 430), (0.6, 470), (1, 760)],
		[(0, 400), (0.6, 450), (1, 650)], [(0, 1000), (0.6, 1100), (1, 1500)], [(0, 0), (0.08, 0.9), (0.8, 1), (1, 0)],
		trill=(27, [(0, 1), (0.75, 1), (0.9, 0.3), (1, 0.3)])),
	# The same trill built harmonic by harmonic: cleaner, rolled most of the way and rising at the end.
	"sharpie-trill-clean": lambda: meow(0.45, [(0, 480), (0.6, 520), (1, 760)],
		[(0, (0, -6, -14, -24, -32, -40)), (1, (0, -4, -10, -20, -30, -40))], [(0, 0), (0.08, 0.9), (0.8, 1), (1, 0)],
		trill=(27, [(0, 1), (0.72, 1), (0.88, 0.2), (1, 0.2)]), seed=9),
	# A grumpy, low "mrrow".
	"sharpie-mrrow": lambda: meow(0.7, [(0, 380), (0.4, 470), (1, 350)],
		[(0, (0, -6, -10, -18, -26, -34)), (0.45, (-6, 0, -4, -12, -20, -30)), (1, MEOW_CLOSE)],
		[(0, 0), (0.08, 0.7), (0.5, 1), (1, 0)], trill=(25, [(0, 1), (0.25, 1), (0.32, 0), (1, 0)]), seed=11),
	# A purr, three breaths long: the low rumble cats make, here short and soft.
	"sharpie-purr": lambda: place([(i * 0.32, voice(0.3, [(0, 26 if i % 2 == 0 else 24), (1, 26)], [(0, 350), (1, 320)],
		[(0, 900), (1, 850)], [(0, 0), (0.2, 1), (0.8, 0.8), (1, 0)], breath=0.15, vibrato=0.1, seed=20 + i, bright=700), 1) for i in range(3)], 0.95),
}


def write(out, name, y):
	os.makedirs(out, exist_ok=True)
	with tempfile.TemporaryDirectory() as tmp:
		path = os.path.join(tmp, name + ".wav")
		with wave.open(path, "wb") as w:
			w.setnchannels(1)
			w.setsampwidth(2)
			w.setframerate(SR)
			w.writeframes((y * 32767).astype("<i2").tobytes())
		subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-c:a", "libvorbis", "-q:a", "6",
						"-map_metadata", "-1", "-fflags", "+bitexact", os.path.join(out, name + ".ogg")], check=True)


if __name__ == "__main__":
	for name, make in {**SOUNDS, **CAT_SOUNDS}.items():
		# a voice holds its level where a struck bar decays at once, so at the same peak it sounds louder: 4 dB down
		y = finish(make()) * (10 ** (-4 / 20) if name in CAT_SOUNDS else 1)
		if name in CAT_SOUNDS:
			write(os.path.join(ROOT, "sounds-sharpie", "sounds"), name.removeprefix("sharpie-"), y)
		else:
			write(os.path.join(ROOT, "sounds-sharpmush-notifications", "sounds"), name, y)
		print(f"{name}: {len(y) / SR:.2f} s")
