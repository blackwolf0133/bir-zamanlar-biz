# Anı formatı (episodes/NNN_slug.json)

Alanlar: `id`, `duzen` (isteğe bağlı müzik: "org" / "baglama" / "gitar" / "piyano"; boşsa seed seçer), `title`, `mevsim` ("kis" / "yaz": ortam sesi), `seed` (benzersiz), `baslik` (üstte sabit 2 satır, her biri ≤ 28 karakter,
ikinci satır "..." ile biter), `caption` (soru + emoji, boş satır, "Seninle birlikte özleyecek arkadaşına gönder 🤍"), `hashtags` (TAM 5, sonuncusu #birzamanlarbiz),
`characters` ({AD: İngilizce ayırt edici tarif}), `scenes` (TAM 8: `{"donem": "s"|"g", "prompt": "..."}`).

## Kurgu (8 sahne)
1-2 `s` (bugün): yalnız yetişkin (ADAM ya da KADIN) bugünkü hayatta, hatırayı tetikleyen bir nesne/an; 2. sahne yakın plan nesne.
3-7 `g` (hatıra): 1990'lar Türkiye, aynı anının adım adım akışı (hazırlık → doruk mutluluk anı → sıcak kapanış). Çocuk 6 yaşında.
8 `s`: bugüne dönüş; yetişkin hatırayı küçük bir hareketle yaşatır, hafif gülümseme (hüzünlü ama umutlu son).

## Kurallar
- Konular evrensel ve mutlu: aile, mahalle, okul, bayram, köy, oyunlar, yiyecekler. Siyaset, din tartışması, marka adı, ünlü kişi yok.
- Prompt İngilizce, somut; sahnede en fazla 3 kişi; kişi sayısını açık yaz; yazı/tabela isteme; eşyalar yüzsüz.
- Karakter tarifleri bölüm içinde tutarlı (aynı kıyafet); ADAM/KADIN tarifleri tools/anilar.py'deki gibi sabit.
- Mevsim çeşitliliği: kış ve yaz anılarını sırayla karıştır; aynı konu tekrar etmesin.
- Başka hesapların videolarını, çizimlerini, metinlerini ASLA kopyalama.

## Müzik ve son yazı (7 Aralık, kullanıcı isteği)
- Müzik `engine/muzik.py`: 90'lar havasında ÖZGÜN ve telifsiz (org, bağlama, klasik gitar, piyano + kaset efekti). Gerçek şarkı/telifli müzik ASLA eklenmez.
- Videonun son ~4 sn'sinde: "Özlenen günler..." / "Seninle birlikte özleyecek" / "arkadaşına gönder ♡" (engine/video.py, `son_yazi` alanıyla değiştirilebilir).
- Lisanslı hazır müzik: `assets/muzik/katalog.json` (yalnız lisansı doğrulanmış CC BY / CC BY-SA / CC0, `onay: true`). Varsa robot anının seed'ine göre birini seçer,
  en uygun ~28 sn'lik bölümü alır ve açıklamaya "🎵 Müzik: Sanatçı – Parça (lisans)" satırını ekler. Anıda `"parca": "dosya.mp3"` ile belirli bir parça, `"parca": "kendi"` ile özgün müzik seçilebilir.
