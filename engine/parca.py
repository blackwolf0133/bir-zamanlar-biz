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
    # karışık: onaylı parçalar + özgün müziğimiz sırayla (parça azken her video aynı olmasın)
    havuz = liste + ([None] if len(liste) < 4 else [])
    return havuz[int(ep.get("seed", 0)) % len(havuz)]


def kredi(ep):
    x = secilen_parca(ep)
    if not x:
        return ""
    return (f"🎵 Müzik: \"{x['parca']}\" – {x['sanatci']} ({x.get('kaynak', '')}) · {x['lisans']} {x.get('lisans_url', '')}"
            " · kısaltılıp sese karıştırılmıştır · Music powered by BreakingCopyright")


def yol(x):
    return os.path.join(ROOT, "assets", "muzik", x["dosya"])
