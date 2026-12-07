"""Bir Zamanlar Biz: çizimlerden 1080x1920 nostalji videosu.
Kamera hareketi + 'hatıraya geçiş' parlaması + dönem renkleri + toz parçacıkları + sabit üst yazı + özgün müzik ve ortam sesi.
Kullanım: python -m engine.video <bölüm.json> <çizim_klasörü> <çıktı.mp4>   (çizimler: sahne1.png ... sahneN.png)
Ortam: STILLS="1,6.5,12" -> sadece kontrol kareleri (stills.jpg)."""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.signal import butter, lfilter, fftconvolve

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, SR = 1080, 1920, 30, 48000
FONT = os.path.join(ROOT, "fonts", "Poppins-Bold.ttf")
GECIS = .4


def ease(u):
    u = min(1, max(0, u)); return u * u * u * (u * (6 * u - 15) + 10)


class Bolum:
    def __init__(self, ep, img_dir):
        self.ep = ep
        self.rng = np.random.default_rng(int(ep.get("seed", 1)))
        sc = ep["scenes"]
        n = len(sc)
        # süreler: ilk sahne biraz uzun, son sahne kararmayla uzun
        sure = [float(s.get("sure", 3.2)) for s in sc]
        if "sure" not in sc[0]:
            sure[0] = 3.6
        if "sure" not in sc[-1]:
            sure[-1] = 5.4  # sondaki "gönder" yazısına yer
        self.plan = []
        t = 0.0
        for i, s in enumerate(sc):
            a = max(0.0, t - (GECIS if i else 0))
            b = t + sure[i]
            yon = 1 if i % 2 == 0 else -1
            z0, z1 = (1.03, 1.13) if yon > 0 else (1.13, 1.03)
            kx = float(self.rng.uniform(-.04, .04)); ky = float(self.rng.uniform(-.02, .02))
            self.plan.append(dict(i=i + 1, a=a, b=b, z0=z0, z1=z1, kx=kx, ky=ky, d=s.get("donem", "s")))
            t = b
        self.sure = t
        self.nf = int(self.sure * FPS)
        self.res = {p["i"]: self._yukle(os.path.join(img_dir, f"sahne{p['i']}.png")) for p in self.plan}
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        self.vin = 1 - .55 * np.clip(((xx / W - .5) ** 2 * 1.1 + (yy / H - .5) ** 2 * .9) * 2.2, 0, 1) ** 1.6
        r = np.random.default_rng(1)
        self.toz = [(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 6), r.uniform(.2, .7), r.uniform(0, 6.28))
                    for _ in range(70)]
        self.fnt = ImageFont.truetype(FONT, 64)
        self.fnt_son1 = ImageFont.truetype(os.path.join(ROOT, "fonts", "Poppins-Medium.ttf"), 50)
        self.fnt_son2 = ImageFont.truetype(FONT, 58)
        self.son = ep.get("son_yazi", ["Özlenen günler...", "Seninle birlikte özleyecek", "arkadaşına gönder"])
        self.baslik = ep.get("baslik", [])
        self.grain_rng = np.random.default_rng(2)

    @staticmethod
    def _yukle(p):
        im = Image.open(p).convert("RGB")
        w, h = im.size
        if w / h > 9 / 16:
            nw = int(h * 9 / 16); im = im.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
        else:
            nh = int(w * 16 / 9); im = im.crop((0, (h - nh) // 2, w, (h + nh) // 2))
        im = im.resize((int(W * 1.25), int(H * 1.25)), Image.LANCZOS)
        return np.asarray(im, np.float32) / 255.0

    def _kamera(self, a, z, cx, cy):
        hh, ww = a.shape[:2]
        sw, sh = W * 1.25 / z, H * 1.25 / z
        x0 = min(max(0, (ww - sw) / 2 + cx * ww), ww - sw)
        y0 = min(max(0, (hh - sh) / 2 + cy * hh), hh - sh)
        im = Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + sw, y0 + sh))
        return np.asarray(im, np.float32) / 255.0

    @staticmethod
    def _renk(a, d, t, k):
        g = a.mean(-1, keepdims=True)
        if d == "g":  # hatıra: sıcak, hafif soluk, ışık titremesi
            a = a * .86 + g * .14
            a = a * np.array([1.08, 1.0, .86]) + np.array([.035, .02, 0])
            a *= 1 + .03 * math.sin(t * 9.3 + k) * math.sin(t * 5.1)
            return np.clip(a, 0, 1) ** .95
        a = a * .9 + g * .1
        return a * np.array([.94, .98, 1.07])

    def _tek(self, p, t):
        u = ease((t - p["a"]) / (p["b"] - p["a"]))
        im = self._kamera(self.res[p["i"]], p["z0"] + (p["z1"] - p["z0"]) * u, p["kx"] * u, p["ky"] * u)
        return self._renk(im, p["d"], t, p["i"])

    def _yazi(self, img, t):
        al = min(1, t / .6) * min(1, max(0, (self.sure - .3 - t) / 1.0))
        if al <= 0 or not self.baslik:
            return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for i, s in enumerate(self.baslik):
            d.text((W / 2, 250 + i * 84), s, font=self.fnt, fill=(255, 255, 255, 255), anchor="mm",
                   stroke_width=4, stroke_fill=(0, 0, 0, 150))
        sh = lay.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * .55 * al))
        gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gl.putalpha(sh)
        img.alpha_composite(gl, (0, 6))
        if al < 1:
            lay.putalpha(lay.getchannel("A").point(lambda v: int(v * al)))
        img.alpha_composite(lay)

    def _toz(self, img, t):
        d = ImageDraw.Draw(img, "RGBA")
        for x, y, r, s, ph in self.toz:
            px = (x + math.sin(t * .6 + ph) * 30) % W
            py = (y - t * 28 * s) % H
            al = int(70 + 60 * math.sin(t * 1.7 + ph))
            d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 220, 160, max(0, al)))

    def kare(self, f):
        t = f / FPS
        ak = [p for p in self.plan if p["a"] - .01 <= t <= p["b"] + .01] or [self.plan[-1]]
        if len(ak) == 1:
            out = self._tek(ak[0], t)
        else:
            p, q = ak[0], ak[1]
            u = ease((t - q["a"]) / max(.01, p["b"] - q["a"]))
            A, B = self._tek(p, t), self._tek(q, t)
            if p["d"] != q["d"]:  # dönem değişimi: parlayarak geçiş
                fl = math.sin(u * math.pi)
                A = A + fl * .55 * (np.array([1, .9, .75]) if q["d"] == "g" else np.array([.8, .88, 1]))
            out = A * (1 - u) + B * u
        out = np.clip(out * self.vin[..., None], 0, 1)
        if t > self.sure - 1.6:
            out *= max(0, (self.sure - t) / 1.6) ** .8
        out = out + self.grain_rng.normal(0, .012, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)
        img = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
        if any(p["d"] == "g" for p in ak):
            self._toz(img, t)
        self._yazi(img, t)
        self._son(img, t)
        return img.convert("RGB")

    def _son(self, img, t):
        """Son 4 sn: 'Özlenen günler... Seninle birlikte özleyecek arkadaşına gönder ♡'"""
        bas = self.sure - 4.2
        if t < bas or not self.son:
            return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        y = 1330
        for i, s in enumerate(self.son):
            al = min(1, max(0, (t - bas - i * .45) / .6)) * min(1, max(0, (self.sure - .15 - t) / .5))
            if al <= 0:
                continue
            f = self.fnt_son1 if i == 0 else self.fnt_son2
            col = (255, 226, 180) if i == 0 else (255, 255, 255)
            d.text((W / 2, y), s, font=f, fill=col + (int(255 * al),), anchor="mm", stroke_width=4,
                   stroke_fill=(0, 0, 0, int(140 * al)))
            if i == len(self.son) - 1:  # kalp
                tw = d.textlength(s, font=f)
                cx, cy, r = W / 2 + tw / 2 + 44, y + 2, 15
                hk = [(cx, cy + r * 1.5)]
                for a in np.linspace(0, 2 * np.pi, 60):
                    hx = 16 * np.sin(a) ** 3
                    hy = 13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)
                    hk.append((cx + hx * r / 16 * 1.6, cy - hy * r / 16 * 1.6))
                d.polygon(hk[1:], fill=(235, 70, 80, int(255 * al)), outline=(0, 0, 0, int(120 * al)))
            y += 80 if i == 0 else 74
        sh = lay.getchannel("A").filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * .5))
        gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gl.putalpha(sh)
        img.alpha_composite(gl, (0, 6))
        img.alpha_composite(lay)

    # ---------------- ses ----------------
    def ses(self):
        n = int((self.sure + 1) * SR)
        from engine.parca import secilen_parca, yol
        pr = secilen_parca(self.ep)
        if ig_ses_aktif(self.ep):
            # 7 Aralık: videoda müzik olursa Instagram onu tanıyıp etiketliyor ve seçilen Instagram sesini uygulamıyor.
            # Instagram sesi kullanılacaksa video müziksiz (yalnız çok hafif ortam sesi) üretilir.
            print("müzik: yok (Instagram sesi eklenecek)", flush=True)
            n = int(self.sure * SR)
            x = ortam(self, n + SR)[:n] * .25
            x *= np.minimum(1, np.minimum(np.arange(n) / (SR * .3), (n - np.arange(n)) / (SR * 2.0)))
            return x
        if pr:
            mz = hazir_muzik(yol(pr), self.sure)
            print("müzik:", pr["sanatci"], "-", pr["parca"], flush=True)
        else:
            from engine.muzik import muzik as muzik90
            mz, duzen = muzik90(self.sure, int(self.ep.get("seed", 1)), self.ep.get("duzen"))
            print("müzik düzeni:", duzen, flush=True)
        x = mz * .9 + ortam(self, n)[:len(mz)] * .7
        x = x[:int(self.sure * SR)]
        m = len(x)
        x *= np.minimum(1, np.minimum(np.arange(m) / (SR * .3), (m - np.arange(m)) / (SR * 2.0)))
        return x / (np.abs(x).max() / .9)


def hazir_muzik(p, sure):
    """Lisanslı parçadan videonun süresi kadar en uygun bölümü al (sessiz giriş/çıkışları atla,
    enerjisi yüksek ama ani zirvesi olmayan bölüm), yumuşak gir/çık."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    n = int(sure * SR)
    if len(x) <= n:
        x = np.pad(x, (0, n - len(x) + 1))
        bas = 0
    else:
        blok = SR // 2
        e = np.sqrt(np.convolve(x ** 2, np.ones(blok) / blok, "valid")[::blok])
        w = int(sure * 2)
        best, bas = -1e9, 0
        for i in range(0, max(1, len(e) - w)):
            seg = e[i:i + w]
            puan = seg.mean() - .6 * seg.std() - (0.3 if i * .5 < 6 else 0)  # baştaki girişi biraz cezalandır
            if puan > best:
                best, bas = puan, i * blok
    y = x[bas:bas + n].copy()
    y *= np.minimum(1, np.minimum(np.arange(n) / (SR * 1.2), (n - np.arange(n)) / (SR * 2.2)))
    return y / max(1e-6, np.abs(y).max()) * .85


def ig_ses_aktif(ep):
    if ep.get("ig_ses") == "yok":
        return False
    try:
        k = json.load(open(os.path.join(ROOT, "kanal", "ig_ses.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return bool(k.get("aktif") and (k.get("sesler") or ep.get("ig_ses")))


def nota(n):
    return 440 * 2 ** ((n - 69) / 12)


def piyano(fr, sure, hiz=1.0):
    tt = np.arange(int(sure * SR)) / SR
    y = np.zeros_like(tt)
    for k, a in enumerate([1, .55, .3, .18, .1, .06], 1):
        y += a * np.sin(2 * np.pi * fr * k * tt * (1 + .0004 * k * k)) * np.exp(-tt * (1.4 + k * .9) * hiz)
    return y * np.minimum(1, tt / .006)


def kutucuk(fr, sure):
    tt = np.arange(int(sure * SR)) / SR
    y = (np.sin(2 * np.pi * fr * tt) + .35 * np.sin(2 * np.pi * fr * 3.01 * tt) * np.exp(-tt * 6)
         + .2 * np.sin(2 * np.pi * fr * 5.4 * tt) * np.exp(-tt * 12))
    return y * np.exp(-tt * 2.6) * np.minimum(1, tt / .002)


def yanki(x, sure=2.4, k=.32):
    r = np.random.default_rng(3)
    n = int(sure * SR)
    ir = r.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 3.2)
    ir[:int(.02 * SR)] = 0
    ir /= np.abs(ir).sum() ** .5 * 40
    return x * (1 - k) + fftconvolve(x, ir)[:len(x)] * k * 6


AKORLAR = [  # (akor dizisi, bas) — hepsi hüzünlü-sıcak
    ([[57, 60, 64], [53, 57, 60], [48, 55, 60, 64], [55, 59, 62]], [45, 41, 48, 43]),        # Am F C G
    ([[48, 52, 55], [57, 60, 64], [53, 57, 60], [55, 59, 62]], [36, 45, 41, 43]),            # C Am F G
    ([[57, 60, 64], [55, 59, 62], [53, 57, 60], [52, 56, 59]], [45, 43, 41, 40]),            # Am G F E
    ([[53, 57, 60, 64], [48, 52, 55], [55, 59, 62], [57, 60, 64]], [41, 36, 43, 45]),        # Fmaj7 C G Am
]


def muzik(sure, seed):
    r = np.random.default_rng(seed)
    n = int((sure + 1) * SR)
    m = np.zeros(n)
    akor, bas = AKORLAR[seed % len(AKORLAR)]
    ton = int(r.integers(-2, 3))
    bpm = float(r.uniform(66, 78)); vur = 60 / bpm
    olcek = [60, 62, 64, 67, 69, 72, 74, 76]  # pentatonik (do-re-mi-sol-la)
    mel = []
    j = int(r.integers(2, 6))
    for _ in range(64):
        j = int(np.clip(j + r.choice([-2, -1, -1, 0, 1, 1, 2]), 0, len(olcek) - 1))
        mel.append(None if r.random() < .15 else olcek[j])
    t, k = .25, 0
    while t < sure - 1.5:
        ak = akor[k % 4]
        for q, nn in enumerate(ak):
            s0 = int((t + q * vur / 2) * SR); y = piyano(nota(nn + ton), 3.5) * .16
            e = min(n, s0 + len(y)); m[s0:e] += y[:e - s0]
        s0 = int(t * SR); y = piyano(nota(bas[k % 4] + ton), 4.0, .7) * .22
        e = min(n, s0 + len(y)); m[s0:e] += y[:e - s0]
        if t > 3.0:
            for q in range(4):
                nn = mel[(k * 4 + q) % len(mel)]
                if nn is None:
                    continue
                s0 = int((t + q * vur) * SR); y = kutucuk(nota(nn + 12 + ton), 2.0) * .09
                e = min(n, s0 + len(y)); m[s0:e] += y[:e - s0]
        t += 4 * vur; k += 1
    return yanki(m)


def ortam(b, n):
    r = np.random.default_rng(9)
    tt = np.arange(n) / SR
    gec = np.zeros(n)
    for p in b.plan:
        if p["d"] == "g":
            gec[int(p["a"] * SR):int(p["b"] * SR)] = 1
    gec = np.convolve(gec, np.ones(SR) / SR, "same")
    mevsim = b.ep.get("mevsim", "kis")
    bb, aa = butter(2, [150 / (SR / 2), 700 / (SR / 2)], "band")
    bugun = lfilter(bb, aa, r.normal(0, 1, n)) * (.5 + .5 * np.sin(tt * .7)) * .05  # şehir/rüzgâr uğultusu
    if mevsim == "kis":  # hatırada soba çıtırtısı
        cit = np.zeros(n)
        for _ in range(int(12 * (gec > .5).sum() / SR)):
            s0 = int(r.uniform(0, n / SR - .1) * SR)
            if gec[s0] < .5:
                continue
            L = min(int(r.uniform(.002, .02) * SR), n - s0)
            cit[s0:s0 + L] += r.normal(0, 1, L) * np.exp(-np.arange(L) / (L / 4)) * r.uniform(.05, .25)
        hat = lfilter(*butter(2, 1500 / (SR / 2), "high"), cit) * .9
    else:  # yaz: cırcır böceği + uzak kuşlar
        cir = np.sin(2 * np.pi * 4200 * tt) * (np.sin(2 * np.pi * 28 * tt) > .6) * (np.sin(2 * np.pi * .9 * tt) > -.2) * .012
        kus = np.zeros(n)
        for _ in range(int(n / SR / 2)):
            s0 = int(r.uniform(0, n / SR - .5) * SR); L = int(.12 * SR)
            f0 = r.uniform(2500, 4000); tl = np.arange(L) / SR
            kus[s0:s0 + L] += np.sin(2 * np.pi * (f0 + 1500 * tl / .12) * tl) * np.sin(np.pi * tl / .12) * .02
        hat = cir + kus
    return bugun * (1 - gec) + hat * gec


def render_episode(ep_path, img_dir, out):
    ep = json.load(open(ep_path, encoding="utf-8"))
    b = Bolum(ep, img_dir)
    if os.environ.get("STILLS"):
        ks = [int(float(v) * FPS) for v in os.environ["STILLS"].split(",")]
        ims = [b.kare(min(k, b.nf - 1)).resize((270, 480)) for k in ks]
        sh = Image.new("RGB", (270 * len(ims), 480))
        for i, im in enumerate(ims):
            sh.paste(im, (i * 270, 0))
        sh.save("stills.jpg", quality=85)
        return
    raw = out + ".raw"
    open(raw, "wb").write((b.ses() * 32767).astype("<i2").tobytes())
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", raw,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-profile:v", "main", "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                          "-af", ("volume=1.0" if ig_ses_aktif(ep) else "loudnorm=I=-15:TP=-1.5"), "-shortest", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for f in range(b.nf):
        p.stdin.write(b.kare(f).tobytes())
        if f % 150 == 0:
            print(f"{f}/{b.nf}", flush=True)
    p.stdin.close()
    p.wait()
    os.remove(raw)
    if p.returncode:
        raise SystemExit("ffmpeg hatası")
    print(f"bitti: {out} ({b.sure:.1f} sn)")


if __name__ == "__main__":
    render_episode(sys.argv[1], sys.argv[2], sys.argv[3])
