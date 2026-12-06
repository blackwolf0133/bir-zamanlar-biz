# Bir Zamanlar Biz (@bir.zamanlar.biz.tr)

Çocukluğumuzun mutlu anlarını anlatan ~27 sn'lik nostaljik Reels. Her gün **07:00** ve **19:00** (Türkiye).
Kurgu: bugün (yalnız yetişkin) → parlayarak hatıraya geçiş (sıcak renkler, 1990'lar Türkiye) → yeniden bugün.
Üstte sabit iki satırlık yazı, seslendirme yok; özgün piyano + müzik kutusu ezgisi ve ortam sesi (kışın soba çıtırtısı, yazın cırcır böceği).

## Nasıl çalışır
- **Hazırla** (`hazirla.yml`): sıradaki anının 8 sahnesini ayrı makinelerde çizer (FLUX.2-klein-4B, `engine/ciz.py`, Gemini ile hata kontrolü),
  `engine/video.py` ile birleştirir ve `hazir-<id>` sürümüne koyar. Önde 4 hazır video olana kadar kendini yeniden başlatır.
- **Günlük paylaşım** (`gunluk-paylasim.yml`): `saat_kapisi.py` vakit dediyse hazır sıradaki videoyu paylaşır, `state/posted.json`'a yazar.
- **Nabız** (`nabiz.yml`): vakitleri 5 dakikada bir izleyip paylaşımı tetikleyen, kendini yenileyen zamanlayıcı.
- **Yayın kilidi:** `assets/yayinda` dosyası yoksa hiçbir şey paylaşılmaz.
- **Bağlantı testi** (`baglanti-testi.yml`): paylaşmadan hesabı kontrol eder.

## Secret / Variable (kullanıcı ekler; sohbete asla yapıştırılmaz)
- Secrets: `IG_USER_ID`, `IG_ACCESS_TOKEN`, `GEMINI_API_KEY` (sadece çizim kontrolü için, yoksa kontrol atlanır)
- Variable: `IG_USERNAME` = `bir.zamanlar.biz.tr` (yanlış hesaba paylaşımı önleyen kilit)

## Anı yazma kuralları
`docs/senaryo_formati.md`
