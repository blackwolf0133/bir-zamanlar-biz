"""90'lar havasında ÖZGÜN, telifsiz duygusal müzik (tamamen kodla üretilir).
Dört çalgı düzeni (bölümün seed'ine göre): org (90'lar klavye), bağlama + yaylı, klasik gitar + yaylı, piyano + müzik kutusu.
Hepsi kaset efektinden geçer: hız dalgalanması (wow/flutter), cızırtı, yumuşak doyma, tiz kesme."""
import numpy as np
from scipy.signal import butter, lfilter, fftconvolve

SR = 48000

# Am - Dm - G - C - F - Dm - E - Am  (90'lar Türk pop/arabesk baladlarının tanıdık yürüyüşü)
AKOR = [[57, 60, 64], [50, 53, 57], [55, 59, 62], [48, 52, 55], [53, 57, 60], [50, 53, 57], [52, 56, 59], [57, 60, 64]]
BAS = [45, 38, 43, 36, 41, 38, 40, 45]
# ezgiler: (nota, vuruş) — her biri 8 ölçü x 4 vuruş
EZGI = [
    [(76, 1.5), (74, .5), (72, 1), (71, 1), (69, 2), (65, 1), (69, 1), (74, 1.5), (72, .5), (71, 1), (67, 1),
     (72, 3), (76, 1), (77, 1.5), (76, .5), (74, 1), (72, 1), (74, 1), (77, 1), (76, 1), (74, 1),
     (71, 1.5), (72, .5), (74, 1), (68, 1), (69, 4)],
    [(None, 1), (69, 1), (72, 1), (76, 1), (74, 3), (72, 1), (71, 2), (67, 2), (72, 2), (None, 1), (64, 1),
     (65, 1), (69, 1), (72, 1), (77, 1), (74, 2), (72, 1), (71, 1), (68, 2), (71, 1), (74, 1), (72, 2), (69, 2)],
    [(81, 1), (79, 1), (77, 1), (76, 1), (77, 2), (74, 2), (74, 1), (76, 1), (74, 1), (71, 1), (72, 4),
     (72, 1), (74, 1), (76, 1), (77, 1), (77, 1), (76, 1), (74, 1), (72, 1), (71, 2), (74, 2), (69, 4)],
]


def nf(n):
    return 440 * 2 ** ((n - 69) / 12)


def zarf(n, a, d_hiz, rel=.08):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-3)) * np.exp(-t * d_hiz)
    r = int(rel * SR)
    if n > r:
        e[-r:] *= np.linspace(1, 0, r)
    return e


def org(f, sure):
    """90'lar klavye org sesi: iki hafif ayarı kaçık testere + titreşim."""
    n = int(sure * SR); t = np.arange(n) / SR
    vib = 1 + .004 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / .4)
    y = np.zeros(n)
    for det in (-.0035, .0035):
        ph = 2 * np.pi * f * (1 + det) * np.cumsum(vib) / SR
        for k in range(1, 7):
            y += np.sin(k * ph) / k * (.9 if k % 2 else .55)
    return y * zarf(n, .03, .35) * .22


def pena(f, sure, cift=True, parlak=.5):
    """Karplus-Strong tel sesi (bağlama: çift tel; gitar: tek tel, yumuşak)."""
    n = int(sure * SR)
    out = np.zeros(n)
    rng = np.random.default_rng(int(f * 10))
    for det in ((0, .006) if cift else (0,)):
        L = max(2, int(SR / (f * (1 + det))))
        buf = rng.uniform(-1, 1, L)
        buf = lfilter([parlak, 1 - parlak], [1], buf)
        y = np.empty(n)
        k = .996 if cift else .994
        for i in range(n):
            j = i % L
            y[i] = buf[j]
            buf[j] = k * .5 * (buf[j] + buf[(j + 1) % L])
        out += y
    return out * np.minimum(1, np.arange(n) / (SR * .002)) * .5


def yayli(notalar, sure):
    """Yavaş açılan yaylı/pad akoru."""
    n = int(sure * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for m in notalar:
        for det in (-.004, 0, .004):
            ph = 2 * np.pi * nf(m) * (1 + det) * t
            for k in range(1, 6):
                y += np.sin(k * ph + det * 100) / k
    b, a = butter(2, 2200 / (SR / 2))
    y = lfilter(b, a, y)
    e = np.minimum(1, t / .9) * np.minimum(1, (sure - t) / .6)
    return y * e * .035


def piyano(f, sure, hiz=1.0):
    n = int(sure * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for k, a in enumerate([1, .55, .3, .18, .1, .06], 1):
        y += a * np.sin(2 * np.pi * f * k * t * (1 + .0004 * k * k)) * np.exp(-t * (1.4 + k * .9) * hiz)
    return y * np.minimum(1, t / .006) * .16


def kutucuk(f, sure):
    n = int(sure * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 6)
         + .2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12))
    return y * np.exp(-t * 2.6) * np.minimum(1, t / .002) * .1


def koy(m, s, y):
    s = int(s * SR)
    if s >= len(m):
        return
    e = min(len(m), s + len(y)); m[s:e] += y[:e - s]


def yanki(x, sure=2.2, k=.3):
    r = np.random.default_rng(3)
    n = int(sure * SR)
    ir = r.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 3.4)
    ir[:int(.025 * SR)] = 0
    ir /= np.sqrt((ir ** 2).sum())
    w = fftconvolve(x, ir)[:len(x)]
    return x * (1 - k) + w * k * 1.6


def kaset(x, seed):
    """Kaset: wow/flutter (zamanla değişen gecikme), cızırtı, tiz kesme, yumuşak doyma."""
    r = np.random.default_rng(seed)
    n = len(x); t = np.arange(n) / SR
    d = .0016 * np.sin(2 * np.pi * .55 * t + r.uniform(0, 6)) + .00025 * np.sin(2 * np.pi * 6.3 * t)
    idx = np.clip(np.arange(n) - (d + .002) * SR, 0, n - 1)
    x = np.interp(idx, np.arange(n), x)
    b, a = butter(2, 8500 / (SR / 2)); x = lfilter(b, a, x)
    b, a = butter(1, 70 / (SR / 2), "high"); x = lfilter(b, a, x)
    x = np.tanh(x * 1.4) / 1.4
    hiss = lfilter(*butter(1, 3000 / (SR / 2), "high"), r.normal(0, 1, n)) * .004
    return x + hiss


DUZENLER = ["org", "baglama", "gitar", "piyano"]


def muzik(sure, seed, duzen=None):
    r = np.random.default_rng(seed)
    duzen = duzen or DUZENLER[seed % len(DUZENLER)]
    ton = int(r.integers(-3, 3))
    bpm = {"org": 72, "baglama": 70, "gitar": 74, "piyano": 70}[duzen] + float(r.uniform(-2, 2))
    vur = 60 / bpm
    olcu = 4 * vur
    ezgi = EZGI[seed // len(DUZENLER) % len(EZGI)]
    n = int((sure + 2) * SR)
    m = np.zeros(n)
    ol = 0
    t0 = .2
    while t0 + ol * olcu < sure:
        bas_t = t0 + ol * olcu
        k = ol % 8
        ak = [a + ton for a in AKOR[k]]
        # eşlik
        if duzen in ("baglama", "gitar", "org"):
            koy(m, bas_t, yayli(ak, olcu + .5) * (.8 if duzen == "org" else 1.0))
        if duzen == "piyano":
            for j, a in enumerate(ak):
                koy(m, bas_t + j * vur / 2, piyano(nf(a), 3.2))
        if duzen == "gitar":
            arp = [ak[0] - 12, ak[1], ak[2], ak[1] + 12 if len(ak) > 1 else ak[0], ak[2], ak[1]]
            for j, a in enumerate(arp):
                koy(m, bas_t + j * vur * 4 / 6, pena(nf(a), 1.6, cift=False, parlak=.35) * .45)
        if duzen == "baglama":
            for j in (0, 2):
                koy(m, bas_t + j * vur, pena(nf(ak[0]), 1.2, parlak=.7) * .25)
        koy(m, bas_t, piyano(nf(BAS[k] + ton), 3.5, .7) * 1.3)  # bas
        ol += 1
    # ezgi: ilk ölçüden sonra girer, video boyunca tekrar
    t = t0 + olcu * (1 if sure > 14 else 0)
    i = 0
    while t < sure - .5:
        nota, v = ezgi[i % len(ezgi)]
        if nota is not None:
            f = nf(nota + ton)
            if duzen == "org":
                koy(m, t, org(f, v * vur + .25))
            elif duzen == "baglama":
                koy(m, t, pena(f, max(.8, v * vur + .4), parlak=.75) * .55)
                if v >= 1.5:  # uzun notada tekrar vuruş (tremolo hissi)
                    koy(m, t + v * vur / 2, pena(f, .8, parlak=.75) * .3)
            elif duzen == "gitar":
                koy(m, t, pena(f, max(1.0, v * vur + .5), cift=False, parlak=.45) * .7)
            else:
                koy(m, t, kutucuk(nf(nota + 12 + ton), 2.0))
        t += v * vur
        i += 1
    m = yanki(m)
    m = m[:int(sure * SR)]
    m /= max(1e-6, np.abs(m).max())
    return kaset(m * .8, seed), duzen
