"""Bir Zamanlar Biz: tek sahne çizimi (FLUX.2-klein-4B, stable-diffusion.cpp, CPU; Gemini ile hata kontrolü).
Kullanım: python -m engine.ciz <bölüm.json> <sahne_no> <sd-cli> <çıktı_klasörü>  ->  <çıktı>/sahne<N>.png"""
import json, os, subprocess, sys, time

from engine.flux import fetch, MODEL, kalite

STYLE = ("Detailed 2D cartoon illustration in the style of a modern adult animated sitcom, clean dark outlines, "
         "flat cel shading with soft gradients, expressive simple faces with large eyes, cozy cinematic lighting, "
         "richly detailed lived-in environment full of small everyday objects, warm nostalgic mood, vertical composition, "
         "only the characters described, no extra people, objects are plain objects without faces or eyes, "
         "no text, no letters, no numbers, no logo, no watermark.")
W, H = 720, 1280


def tarif(ep, idx):
    d = ep["scenes"][idx - 1]["prompt"]
    for k, v in ep.get("characters", {}).items():
        d = d.replace("{" + k + "}", v)
    return d


def main():
    ep_path, idx, sd, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    ep = json.load(open(ep_path, encoding="utf-8"))
    if idx > len(ep["scenes"]):
        print(f"{idx}. sahne yok, atlanıyor.")
        return
    os.makedirs(out, exist_ok=True)
    desc = tarif(ep, idx)
    paths = {k: fetch(MODEL[k]) for k in ("diffusion", "llm", "vae")}
    deneme = int(os.environ.get("CIZIM_DENEME", "2"))
    en_iyi = None
    for n in range(deneme):
        seed = int(ep.get("seed", 100)) + idx * 7 + 1000 * n
        yol = os.path.join(out, f"_s{idx}_{n}.png")
        t = time.time()
        r = subprocess.run([sd, "--diffusion-model", paths["diffusion"], "--llm", paths["llm"], "--vae", paths["vae"],
                            "-p", f"{desc} {STYLE}", "--cfg-scale", "1.0", "--steps", str(MODEL["steps"]),
                            "--sampling-method", "euler", "-W", str(W), "-H", str(H), "-s", str(seed),
                            "-t", str(os.cpu_count() or 4), "-o", yol], capture_output=True, text=True)
        if r.returncode or not os.path.exists(yol):
            print(r.stdout[-2000:], r.stderr[-2000:])
            raise SystemExit(f"sahne {idx} çizilemedi")
        print(f"sahne {idx} deneme {n + 1} (tohum {seed}): {time.time() - t:.0f} sn", flush=True)
        q = kalite(yol, desc)
        s = 0 if q is None else q[1]
        print("  kontrol:", q, flush=True)
        if en_iyi is None or s < en_iyi[0]:
            en_iyi = (s, yol)
        if q is None or (q[0] and s <= 2):
            break
    os.replace(en_iyi[1], os.path.join(out, f"sahne{idx}.png"))
    for f in os.listdir(out):
        if f.startswith(f"_s{idx}_"):
            os.remove(os.path.join(out, f))


if __name__ == "__main__":
    main()
