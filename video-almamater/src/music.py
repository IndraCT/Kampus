"""Synthesise the 60-second score + SFX for "Beda Jalan, Satu Almamater".

Pure numpy: piano (additive, slightly inharmonic), warm pad, soft pulse,
riser, logo hit, plus scene SFX (birds, keyboard, service bell, jet,
crickets). Writes 48 kHz stereo WAV.

    python3 music.py out.wav
"""
import sys, wave
import numpy as np

SR = 48000
DUR = 60.0
N = int(SR * DUR)
rs = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)

def t_(n): return np.arange(n) / SR
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)

def add(sig, at, pan=0.0, gain=1.0):
    i = int(at * SR)
    if i < 0: sig = sig[-i:]; i = 0
    if i >= N: return
    sig = sig[: N - i] * gain
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    L[i:i + len(sig)] += sig * l * 1.414
    R[i:i + len(sig)] += sig * r * 1.414

def piano(m, vel=0.6, dur=3.5):
    f = mtof(m); n = int(SR * dur); t = t_(n)
    s = np.zeros(n)
    B = 0.0004
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + B * k * k)
        if fk > 16000: break
        dec = np.exp(-t * (0.9 + 0.55 * k) * (f / 400) ** 0.3)
        s += (0.55 ** (k - 1)) * np.sin(2 * np.pi * fk * t + rs.random() * 6) * dec
    att = np.minimum(1, t / 0.004)
    ham = rs.normal(0, 1, n) * np.exp(-t * 90) * 0.03
    rel = np.minimum(1, (dur - t) / 0.25).clip(0, 1)
    return (s * att + ham) * rel * vel * 0.22

def pad(ms, dur, vel=0.25, bright=0.4):
    n = int(SR * dur); t = t_(n); s = np.zeros(n)
    for m in ms:
        f = mtof(m)
        for det in (-0.07, 0.0, 0.06):
            ff = f * 2 ** (det / 12)
            s += np.sin(2 * np.pi * ff * t + rs.random() * 6) + bright * 0.5 * np.sin(4 * np.pi * ff * t) + bright * 0.2 * np.sin(6 * np.pi * ff * t)
    env = np.minimum(1, t / (dur * 0.35)) * np.minimum(1, (dur - t) / (dur * 0.35))
    return s * env * vel / (len(ms) * 3)

def noise_burst(dur, lp=0.2, decay=30):
    n = int(SR * dur); x = rs.normal(0, 1, n)
    y = np.zeros(n); a = lp; acc = 0.0
    for i in range(n):  # one-pole low-pass
        acc += a * (x[i] - acc); y[i] = acc
    return y * np.exp(-t_(n) * decay)

def lowpass(x, a):
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc += a * (x[i] - acc); y[i] = acc
    return y

# ---------------- harmony (D major, 75 bpm, bar = 3.2 s) ----------------
BAR = 3.2
LOGO = 51.6          # logo hit (campus-night scene, logo fades in)
prog = [  # (root midi, chord tones)
    (50, [62, 66, 69]),  # D
    (45, [61, 64, 69]),  # A
    (47, [62, 66, 71]),  # Bm
    (43, [62, 67, 71]),  # G
]
def section_density(t):
    if t < 7.6: return 1      # sunrise: sparse
    if t < 19.8: return 2     # three stories
    if t < 28.2: return 1     # garden + hero: breathe
    if t < 32.0: return 3     # rack: lift
    if t < 40.4: return 2     # ride home + family: warm
    if t < 48.6: return 3     # together + graduation: climax
    if t < LOGO - 0.4: return 2
    return 0

bar_i = 0; t = 0.0
while t < LOGO - 0.3:
    root, tones = prog[bar_i % 4]
    dens = section_density(t)
    beat = BAR / 4
    patt = {1: [0, 2], 2: [0, 1, 2, 3], 3: [0, .5, 1, 1.5, 2, 2.5, 3, 3.5]}.get(dens, [])
    notes = tones + [tones[1] + 12, tones[0] + 12]
    for j, b in enumerate(patt):
        at = t + b * beat
        if at > LOGO - 0.4: break
        m = notes[(j * 2 + bar_i) % len(notes)]
        vel = 0.42 + 0.12 * (b == 0) + (0.08 if dens == 3 else 0)
        add(piano(m, vel, 2.8), at + rs.normal(0, 0.006), pan=(m - 66) / 24)
    if dens >= 1:
        add(piano(root, 0.38, 3.6), t, pan=-0.1)
    if t >= 7.6:
        warm = t >= 28.2
        add(pad([root + 12] + tones, BAR + 0.8, vel=0.24 if warm else 0.16, bright=0.5 if warm else 0.3), t - 0.2)
    if 28.2 <= t < 48.6:  # soft low pulse on beats
        for b in range(4):
            n = int(SR * 0.5); tt = t_(n)
            add(np.sin(2 * np.pi * 52 * tt * (1 + 0.6 * np.exp(-tt * 30))) * np.exp(-tt * 9) * (0.26 if t >= 40.4 else 0.18), t + b * beat)
    if 40.4 <= t < 48.6:  # strings-like octave melody on top in the climax
        add(pad([tones[2] + 12], BAR + 0.4, vel=0.10, bright=0.8), t)
    t += BAR; bar_i += 1

add(pad([50, 62, 66, 69], 8.0, vel=0.12, bright=0.2), 0.0)

def riser(dur, f0, f1, vel):
    n = int(SR * dur); tt = t_(n); x = rs.normal(0, 1, n)
    a = np.linspace(0.02, 0.35, n); y = np.empty(n); acc = 0.0
    for i in range(n):
        acc += a[i] * (x[i] - acc); y[i] = acc
    sw = np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR) * 0.3
    return (y + sw) * (tt / dur) ** 2 * vel
add(riser(1.0, 200, 900, 0.22), 23.05)          # into the almamater close-up
add(riser(1.2, 180, 1000, 0.22), 43.25)         # into graduation
add(riser(1.4, 150, 1200, 0.30), LOGO - 1.35)   # into the logo

def hit(at, gain):
    n = int(SR * 4.5); tt = t_(n)
    add(np.sin(2 * np.pi * 45 * tt * (1 + 1.2 * np.exp(-tt * 12))) * np.exp(-tt * 1.6) * 0.30 * gain, at)
# graduation swell (44.4)
hit(44.45, 0.6)
add(pad([50, 62, 66, 69, 74, 78], 4.2, vel=0.22, bright=0.8), 44.3)
for k in range(8):
    add(piano([86, 90, 93, 98][k % 4], 0.10, 1.8), 45.0 + k * 0.13, pan=(k % 3 - 1) * 0.6)
# logo hit
hit(LOGO, 1.0)
for m, v in [(38, .5), (50, .45), (57, .4), (62, .45), (66, .4), (69, .38), (74, .32), (78, .26)]:
    add(piano(m, v, 5.0), LOGO + rs.normal(0, 0.004), pan=(m - 62) / 30)
add(pad([50, 57, 62, 66, 69, 74], 5.5, vel=0.32, bright=0.7), LOGO - 0.2)
for k in range(10):
    add(piano([86, 90, 93, 98][k % 4], 0.12, 2.0), LOGO + 0.1 + k * 0.11, pan=(k % 3 - 1) * 0.6)
# end card: gentle resolve, two phrases (programmes, then PMB)
add(pad([50, 62, 66, 69, 74], 6.4, vel=0.18, bright=0.3), 53.6)
for at, m, pan in [(54.4, 74, .3), (54.8, 78, -.3), (55.6, 81, .2), (57.0, 74, -.2), (57.4, 78, .3), (58.2, 86, 0)]:
    add(piano(m, 0.26, 3.0), at, pan=pan)

# ---------------- SFX ----------------
def birds(t0, t1, count, gain):
    for k in range(count):
        at = t0 + rs.random() * (t1 - t0); n = int(SR * 0.12); tt = t_(n)
        f = 3200 + rs.random() * 1600
        ch = np.sin(2 * np.pi * (f * tt + 900 * np.sin(2 * np.pi * 28 * tt) / (2 * np.pi * 28))) * np.sin(np.pi * tt / 0.12) ** 2
        add(ch * gain, at, pan=rs.uniform(-.8, .8))
birds(0.4, 3.8, 12, 0.05)
birds(19.9, 23.8, 10, 0.04)
# leaves rustle in the garden
n = int(SR * 4.0); add(lowpass(rs.normal(0, 1, n), 0.5) * (0.4 + 0.6 * np.sin(np.pi * t_(n) / 4.0)) * 0.03, 19.9)
# keyboard typing
at = 7.9
while at < 10.9:
    add(noise_burst(0.03, lp=0.6, decay=220) * 0.18, at, pan=rs.uniform(-.3, .3))
    at += rs.uniform(0.07, 0.16)
add(noise_burst(0.05, lp=0.5, decay=150) * 0.3, 10.95)
# pen scribble
n = int(SR * 2.1); x = lowpass(rs.normal(0, 1, n), 0.35) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 3.2 * t_(n))))
add(x * 0.05, 12.6, pan=0.3)
# service bell
n = int(SR * 3.0); tt = t_(n); bell = np.zeros(n)
for fr, a, d in [(2093, 1, 1.4), (2093 * 2.76, .5, 2.6), (2093 * 5.4, .25, 4.0), (2093 * 1.002, .6, 1.2)]:
    bell += a * np.sin(2 * np.pi * fr * tt) * np.exp(-tt * d)
add(bell * 0.10 * np.minimum(1, tt / 0.002), 16.05, pan=0.05)
# jet whoosh
n = int(SR * 2.6); tt = t_(n)
add(lowpass(rs.normal(0, 1, n), 0.06) * np.sin(np.pi * tt / 2.6) ** 1.5 * 0.35, 17.1, pan=-0.2)
# fabric swish + blazer slides
for at, gn in [(23.95, .12), (28.35, .08), (28.65, .08), (28.95, .08)]:
    n = int(SR * 0.35); tt = t_(n)
    add(lowpass(rs.normal(0, 1, n), 0.25) * np.sin(np.pi * tt / 0.35) ** 2 * gn, at, pan=rs.uniform(-.4, .4))
# scooter engine (32.0-36.2)
n = int(SR * 4.2); tt = t_(n)
f = 38 + 4 * np.sin(2 * np.pi * 0.3 * tt)
ph = 2 * np.pi * np.cumsum(f) / SR
eng = sum(np.sin(ph * k) / k for k in range(1, 9))
eng = lowpass(eng * (1 + 0.3 * rs.normal(0, 1, n)), 0.12)
add(eng * np.minimum(1, tt / 0.5) * np.minimum(1, (4.2 - tt) / 0.6) * 0.07, 32.0, pan=-0.1)
# kids laughing-ish chirps (short bright blips) as they wave
for at in (33.1, 33.4, 35.2):
    n = int(SR * 0.18); tt = t_(n)
    add(np.sin(2 * np.pi * (900 + 400 * np.sin(2 * np.pi * 7 * tt)) * tt) * np.sin(np.pi * tt / 0.18) ** 2 * 0.025, at, pan=rs.uniform(-.5, .5))
# crickets at night
def crickets(t0, t1):
    at = t0
    while at < t1:
        n = int(SR * 0.09); tt = t_(n)
        c = np.sin(2 * np.pi * 4700 * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * 60 * tt)) * np.sin(np.pi * tt / 0.09)
        add(c * 0.012, at, pan=rs.uniform(-.9, .9))
        at += rs.uniform(0.12, 0.4)
crickets(36.2, 44.3)
crickets(48.7, 53.6)
# graduation crowd cheer + caps whoosh
n = int(SR * 4.0); tt = t_(n)
cheer = lowpass(rs.normal(0, 1, n), 0.25) - lowpass(rs.normal(0, 1, n), 0.04)
cheer *= (0.6 + 0.4 * np.sin(2 * np.pi * 5.3 * tt) * np.sin(2 * np.pi * 3.1 * tt)) * np.minimum(1, tt / 0.5) * np.clip((4.0 - tt) / 1.5, 0, 1)
add(cheer * 0.10, 44.5)
for at in (44.95, 45.15):
    n = int(SR * 0.6); tt = t_(n)
    add(lowpass(rs.normal(0, 1, n), 0.3) * np.sin(np.pi * tt / 0.6) ** 2 * 0.09, at, pan=rs.uniform(-.5, .5))

# ---------------- reverb (FFT convolution) + master ----------------
def reverb(x, secs=2.6, mix=0.22):
    n = int(SR * secs); tt = t_(n)
    ir = rs.normal(0, 1, n) * np.exp(-tt * 3.0 / secs * 2.3)
    ir[: int(SR * 0.012)] = 0
    ir = lowpass(ir, 0.35); ir /= np.sqrt((ir ** 2).sum())
    m = len(x) + n; F = 1 << int(np.ceil(np.log2(m)))
    y = np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(ir, F), F)[: len(x)]
    return x * (1 - mix) + y * mix * 2.2
L = reverb(L); R = reverb(R)
# fades
tt = t_(N)
fade = np.minimum(1, tt / 0.6) * np.clip((DUR - tt) / 1.4, 0, 1)
L *= fade; R *= fade
peak = max(np.abs(L).max(), np.abs(R).max())
g = 0.89 / peak
L = np.tanh(L * g * 1.1) / np.tanh(1.1); R = np.tanh(R * g * 1.1) / np.tanh(1.1)
out = np.stack([L, R], 1)
pcm = (out * 32767 * 0.95).astype('<i2')
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('wrote', sys.argv[1], f'{DUR}s')
