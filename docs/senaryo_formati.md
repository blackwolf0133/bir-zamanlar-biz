# Anı formatı (episodes/NNN_slug.json)

Alanlar: `id`, `title`, `mevsim` ("kis" / "yaz": ortam sesi), `seed` (benzersiz), `baslik` (üstte sabit 2 satır, her biri ≤ 28 karakter,
ikinci satır "..." ile biter), `caption` (soru + emoji, boş satır, "Bu anıyı yaşayan birine gönder 🤍"), `hashtags` (TAM 5, sonuncusu #birzamanlarbiz),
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
