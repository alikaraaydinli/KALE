# KALE — Proje Rehberi (Claude Code için)

## Proje
- **Oyun:** KALE (çalışma adı). Hikâye odaklı, üçüncü şahıs aksiyon-macera.
- **İlham:** Tortumkale köyü ve Tortum Kalesi (Tortum, Erzurum). Oyundaki köy kurgusaldır, gerçek kişi veya olay kullanılmaz.
- **Platform:** Önce PC (Steam), sonra PS5 portu.
- **Tasarım dokümanı:** https://claude.ai/artifact/2qWEUxtMzFaJzgjtBrDzqu (hikâye, karakterler ve mekanikler için asıl kaynak budur)

## Motor ve teknik
- **Engine:** Unreal Engine 5 (Epic Launcher binary build). Sürüm: `5.9`.
- **Şablon:** Third Person.
- **Dil:** Önce Blueprint, performans gereken yerlerde C++.
- **Karakterler:** MetaHuman (Creator + Animator).
- **Ortam:** Landscape + World Partition; ileride fotogrametri (RealityScan).
- **Ses:** MetaSounds.
- **Editör bağlantısı:** UE 5.9 editörü `http://localhost:8000/mcp` adresinde MCP sunucusu açar; `.mcp.json` içinde `unreal` adıyla tanımlı. Editör kapalıyken bu araçlar çalışmaz.
- **Graybox:** `Content/Python/kale_build_graybox.py` → `/Game/Kale/Maps/L_Proto_Village`. Yeniden çalıştırınca "Graybox/Lighting/Gameplay" klasörlerindeki aktörler baştan kurulur.
- **Version control:** Git + Git LFS (`.uasset`, `.umap`, texture/audio LFS'te).
- **PS5 notu:** Konsol paketleme için kaynak koddan derlenmiş motor gerekir. Bu iş Sony PlayStation Partners onayından sonra yapılacak. Şimdilik projeyi binary build ile geliştir, motor sürümünü değiştirme.

## Hikâye özeti
- Ana karakter **Ali** (31), Ankara'da harita mühendisi. Dedesi **Osman**'ın ölümüyle 15 yıl sonra, bir **yaz** günü (temmuz–ağustos) köye döner.
- Dededen kalan defterde kalenin altını gösteren bir kroki var. Köye "jeoloji araştırmacısı" kılığında kaçak defineciler gelir.
- Geceleri kaleden gelen **"çıkın"** sesi yeraltı kanallarındaki bir çökmenin uyarısıdır (Tortum Gölü efsanesinden esinlenildi).
- 1979 yazında kalede bir genç öldü, köy bunu "kaza" diye kapattı.
- Tema: hafıza ve sorumluluk.
- **Bölümler:** 1 Dönüş, 2 Defter, 3 Kale, 4 Yayla, 5 Su, 6 İtiraf, 7 Çıkın.
- **3 son:** Hafıza, Sessizlik, Kayıp. Hangisinin geleceğini köylülerle kurulan güven ve oyuncunun seçimleri belirler.

## Karakterler
| Karakter | Rol |
| --- | --- |
| Ali | Oynanan karakter |
| Dede Osman | Ölü; defter ve geri dönüş sahneleriyle var |
| Muhtar Kâzım (68) | 1979 olayını örten otoriter muhtar |
| Gülizar Nine (82) | Köyün hafızası, ölen gencin annesi |
| Çoban Hasan (59) | Dağı bilen, 1979'da kaçan çocuk; köpeği Karabaş |
| Elif (29) | Ali'nin çocukluk arkadaşı, köy öğretmeni |
| Serdar (45) | Defineci grubun lideri |
| Cemo (17) | Muhtarın torunu, definecilere bilgi satıyor |

Yaşlılar Erzurum ağzıyla konuşur. Diyaloglar karikatüre kaçmamalı.

## Oynanış kuralları
- Silahlı çatışma yok. Ali mühendis; tehlikeyle gizlenme, zekâ ve çevreyi kullanarak başa çıkar.
- Mekanikler: tırmanış/platform, harita-kroki bulmacaları, defter (ipucu sistemi), dayanıklılık (su/gölge/dinlenme), gizlenme, diyalog + güven sistemi, köpek Karabaş.
- Zorluk: Hikâye modu / Gerçekçi mod.

## Şu anki hedef: prototip (dikey kesit)
1. Gri kutularla köy meydanı → kale yolu (ölçek testi)
2. Tırmanış (tutunulabilir kaya kenarları)
3. Defter: etkileşimle (E tuşu) ipucu ekleme
4. Gülizar Nine ile basit diyalog sahnesi

## Çalışma tercihleri
- İletişim Türkçe; kod, isimlendirme ve yorumlar İngilizce.
- Tam yeniden yazım yerine küçük ve hedefli değişiklikler.
- Kısa ve net açıklamalar.
- Asset isimlendirme: `BP_`, `SM_`, `SK_`, `M_`, `MI_`, `T_`, `WBP_`, `ABP_` önekleri.
- Klasör yapısı: `Content/Kale/{Characters,Maps,Blueprints,UI,Audio,Materials}`
