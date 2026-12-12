"""Synthesise the 40-second score + SFX for "Beda Jalan, Satu Almamater".

Pure numpy: piano (additive, slightly inharmonic), warm pad, soft pulse,
riser, logo hit, plus scene SFX (birds, keyboard, service bell, jet,
crickets). Writes 48 kHz stereo WAV.

    python3 music.py out.wav
"""
import sys, wave
import numpy as np

SR = 48000
DUR = 40.0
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
prog = [  # (root midi, chord tones)
    (50, [62, 66, 69]),  # D
    (45, [61, 64, 69]),  # A
    (47, [62, 66, 71]),  # Bm
    (43, [62, 67, 71]),  # G
]
# piano arpeggio pattern through the whole piece, density by section
def section_density(t):
    if t < 7.9: return 1      # intro: sparse
    if t < 19.9: return 2     # stories
    if t < 24.0: return 1     # hero: breathe
    if t < 31.5: return 3     # build
    if t < 34.2: return 2
    return 0

bar_i = 0; t = 0.0
while t < 36.0:
    root, tones = prog[bar_i % 4]
    dens = section_density(t)
    beat = BAR / 4
    patt = {1: [0, 2], 2: [0, 1, 2, 3], 3: [0, .5, 1, 1.5, 2, 2.5, 3, 3.5]}.get(dens, [])
    notes = tones + [tones[1] + 12, tones[0] + 12]
    for j, b in enumerate(patt):
        m = notes[(j * 2 + bar_i) % len(notes)]
        vel = 0.42 + 0.12 * (b == 0) + (0.08 if dens == 3 else 0)
        add(piano(m, vel, 2.8), t + b * beat + rs.normal(0, 0.006), pan=(m - 66) / 24)
    if dens >= 1:
        add(piano(root, 0.38, 3.6), t, pan=-0.1)
    if t >= 7.9:
        add(pad([root + 12] + tones, BAR + 0.8, vel=0.16 if t < 24 else 0.24, bright=0.3 if t < 24 else 0.5), t - 0.2)
    if 24.0 <= t < 31.5:  # soft low pulse on beats
        for b in range(4):
            n = int(SR * 0.5); tt = t_(n)
            add(np.sin(2 * np.pi * 52 * tt * (1 + 0.6 * np.exp(-tt * 30))) * np.exp(-tt * 9) * 0.22, t + b * beat)
    t += BAR; bar_i += 1

# opening pad before stories
add(pad([50, 62, 66, 69], 8.4, vel=0.12, bright=0.2), 0.0)

# riser into the hero shot (19.0 -> 19.9) and into the logo (33.2 -> 34.5)
def riser(dur, f0, f1, vel):
    n = int(SR * dur); tt = t_(n); x = rs.normal(0, 1, n)
    a = np.linspace(0.02, 0.35, n); y = np.empty(n); acc = 0.0
    for i in range(n):
        acc += a[i] * (x[i] - acc); y[i] = acc
    sw = np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, n)) / SR) * 0.3
    return (y + sw) * (tt / dur) ** 2 * vel
add(riser(1.0, 200, 900, 0.25), 18.95)
add(riser(1.4, 150, 1200, 0.32), 33.15)

# logo hit at 34.5: deep boom + full chord + shimmer
n = int(SR * 4.5); tt = t_(n)
boom = np.sin(2 * np.pi * 45 * tt * (1 + 1.2 * np.exp(-tt * 12))) * np.exp(-tt * 1.6) * 0.30
add(boom, 34.5)
for m, v in [(38, .5), (50, .45), (57, .4), (62, .45), (66, .4), (69, .38), (74, .32), (78, .26)]:
    add(piano(m, v, 5.0), 34.5 + rs.normal(0, 0.004), pan=(m - 62) / 30)
add(pad([50, 57, 62, 66, 69, 74], 5.5, vel=0.32, bright=0.7), 34.3)
for k in range(10):  # shimmer bells
    m = [86, 90, 93, 98][k % 4]
    add(piano(m, 0.12, 2.0), 34.6 + k * 0.11, pan=(k % 3 - 1) * 0.6)
# end card soft resolve
add(pad([50, 62, 66, 69, 74], 4.2, vel=0.18, bright=0.3), 36.2)
add(piano(74, 0.3, 3.5), 37.2, pan=.3); add(piano(78, 0.25, 3.0), 37.6, pan=-.3)

# ---------------- SFX ----------------
# birds (0-4.4s): FM chirps
for k in range(12):
    at = 0.4 + rs.random() * 3.8; n = int(SR * 0.12); tt = t_(n)
    f = 3200 + rs.random() * 1600
    ch = np.sin(2 * np.pi * (f * tt + 900 * np.sin(2 * np.pi * 28 * tt) / (2 * np.pi * 28))) * np.sin(np.pi * tt / 0.12) ** 2
    add(ch * 0.05, at, pan=rs.uniform(-.8, .8))
# keyboard typing (8.1-11.2)
at = 8.1
while at < 11.2:
    add(noise_burst(0.03, lp=0.6, decay=220) * 0.18, at, pan=rs.uniform(-.3, .3))
    at += rs.uniform(0.07, 0.16)
add(noise_burst(0.05, lp=0.5, decay=150) * 0.3, 11.15)  # enter
# pen scribble (12.9-15.0)
n = int(SR * 2.1); x = lowpass(rs.normal(0, 1, n), 0.35) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 3.2 * t_(n))))
add(x * 0.05, 12.9, pan=0.3)
# service bell (16.35)
n = int(SR * 3.0); tt = t_(n); bell = np.zeros(n)
for fr, a, d in [(2093, 1, 1.4), (2093 * 2.76, .5, 2.6), (2093 * 5.4, .25, 4.0), (2093 * 1.002, .6, 1.2)]:
    bell += a * np.sin(2 * np.pi * fr * tt) * np.exp(-tt * d)
add(bell * 0.10 * np.minimum(1, tt / 0.002), 16.35, pan=0.05)
# jet whoosh (17.5-19.9)
n = int(SR * 2.6); tt = t_(n); x = rs.normal(0, 1, n)
y = lowpass(x, 0.06) * np.sin(np.pi * tt / 2.6) ** 1.5
add(y * 0.35, 17.4, pan=-0.2)
# fabric swish into hero (19.9) and blazer slides (24.2, 24.5, 24.8)
for at, g in [(19.85, .12), (24.15, .08), (24.45, .08), (24.75, .08)]:
    n = int(SR * 0.35); tt = t_(n)
    add(lowpass(rs.normal(0, 1, n), 0.25) * np.sin(np.pi * tt / 0.35) ** 2 * g, at, pan=rs.uniform(-.4, .4))
# crickets at night (27.7-36.4)
at = 27.7
while at < 36.2:
    n = int(SR * 0.09); tt = t_(n)
    c = np.sin(2 * np.pi * 4700 * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * 60 * tt)) * np.sin(np.pi * tt / 0.09)
    add(c * 0.012, at, pan=rs.uniform(-.9, .9))
    at += rs.uniform(0.12, 0.4)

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
