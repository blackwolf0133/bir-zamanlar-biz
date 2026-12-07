"""Hazır (lisanslı) müzik kataloğu: assets/muzik/katalog.json. Video motoru ve açıklama (caption) aynı seçimi kullanır."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KATALOG = os.path.join(ROOT, "assets", "muzik", "katalog.json")


def onayli():
    try:
        return [p for p in json.load(open(KATALOG, encoding="utf-8"))["parcalar"] if p.get("onay")]
    except (OSError, ValueError, KeyError):
        return []


def secilen_parca(ep):
    """ep['parca']: dosya adı | "kendi" (özgün müzik) | yok (= onaylı katalogdan seed'e göre)."""
    p = ep.get("parca")
    if p == "kendi":
        return None
    liste = onayli()
    if not liste:
        return None
    if p:
        for x in liste:
            if x["dosya"] == p:
                return x
        return None
    return liste[int(ep.get("seed", 0)) % len(liste)]


def kredi(ep):
    x = secilen_parca(ep)
    if not x:
        return ""
    return f"🎵 Müzik: {x['sanatci']} – {x['parca']} ({x['lisans']})" + (f" {x['lisans_url']}" if x.get("lisans_url") else "")


def yol(x):
    return os.path.join(ROOT, "assets", "muzik", x["dosya"])
