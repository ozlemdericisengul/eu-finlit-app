# EU Finansal Okuryazarlık Uygulaması — Kapsam ve Başlangıç Dokümanı

**Sürüm:** 0.1 (taslak) · **Tarih:** 2 Aralık 2026 · **Depo:** `ozlemdericisengul/eu-finlit-app`

> **Yöntem notu.** Bu dokümandaki her sayı bir kaynağa bağlıdır (bkz. §13 Kaynakça). Kaynağı olmayan her değer açıkça **[VARSAYIM]** olarak işaretlenmiştir ve pilot verisiyle değiştirilmek üzere parametre olarak tutulur. Hesaplamaların tamamı `analysis/` klasöründeki Python betikleriyle yeniden üretilebilir.
>
> **Veri sınırları.** (i) OECD/INFE 2023 raporunun ülke tablolarına (Ek D) erişilemedi; bu yüzden ülke bazında INFE skoru **kullanılmadı**, yalnızca toplu ortalamalar kullanıldı. (ii) PISA 2022 ülke skorları OECD raporundan değil, OECD'yi kaynak gösteren AB Ortak Araştırma Merkezi (JRC) raporundan alındı. (iii) Eurobarometer 525 ülke değerleri raporun grafiklerinden okunmuştur; metindeki ülke değerleriyle çapraz kontrol edilmiştir (NL, DK, FI, EE, SI, SE, BE, ES, LV, PT, EL, CY, RO ve AB-27).

---

## 1. Yönetici özeti

- **Sorun:** AB vatandaşlarının yalnızca **%18'i** yüksek finansal okuryazarlık düzeyinde; %64 orta, %18 düşük düzeyde (Flash Eurobarometer 525, 2023, n = 26.139). Tahvil fiyatı–faiz ilişkisini yalnızca **%20**, bileşik faizi **%45** doğru biliyor.
- **Sonuç:** Bilgi eksikliği finansal kırılganlığa yansıyor: 18–65 yaş arasındakilerin **%49'u** en az üç aylık acil durum birikiminden yoksun, **%16'sının** hiç acil durum birikimi yok (AB Finansal Okuryazarlık Stratejisi, COM(2025) 681).
- **Politika penceresi:** Komisyon 30 Eylül 2025'te AB Finansal Okuryazarlık Stratejisi'ni yayımladı; 2027'de ikinci Flash Eurobarometer ile 2023 baz değerine karşı ölçüm yapılacak, finansman Erasmus+, ESF+, Tek Pazar Programı ve TSI üzerinden yönlendiriliyor. Ayrıca 2027'ye kadar özel ve kâr amacı gütmeyen sağlayıcılar için **gönüllü bir AB davranış kuralları metni** hazırlanacak. Bu, tarafsız ve ölçülebilir bir uygulama için doğrudan bir konumlanma fırsatı.
- **Ürün:** Ücretsiz, çok dilli, reklamsız bir web uygulaması (PWA): kısa dersler + hesaplayıcılar/simülatörler + AB baz değerine karşı kendini ölçme. Ürün **yatırım tavsiyesi vermez** (MiFID II sınırı, §8).
- **Hedef ülkeler:** Nesnel bir öncelik endeksine (§3.3) göre ilk dalga **İspanya ve Portekiz** (+ İngilizce), ikinci dalga **Polonya, İtalya, Romanya, Yunanistan**, üçüncü dalga **Fransa, Almanya**.
- **MVP:** 4 haftada yayına alınabilir: 3 modül, 4 hesaplayıcı, 5 soruluk AB karşılaştırmalı test, EN + ES; hesap açma ve kişisel veri yok (GDPR yükü en düşük düzeyde).

---

## 2. Arka plan ve politika bağlamı

| Gösterge | Değer | Kaynak |
|---|---|---|
| AB'de yüksek finansal okuryazarlık | %18 (orta %64, düşük %18) | FE525 (2023) |
| Finansal bilgi skoru yüksek (5 sorudan 4–5 doğru) | %26 (orta %50, düşük %24) | FE525 |
| Finansal davranış skoru yüksek | %65 | FE525 |
| 18–65 yaş, 3 aylık acil durum birikimi olmayan | %49 | COM(2025) 681 |
| Hiç acil durum birikimi olmayan (18+) | %16 | FE525; COM(2025) 681 |
| Yatırım ürünü (fon, hisse, tahvil) sahipliği | %24 | FE525 |
| Özel emeklilik ürünü sahipliği | %22 | FE525 |
| Kripto varlık sahipliği | %6 | FE525 |
| Yatırım tavsiyesinin "öncelikle benim çıkarıma" olduğuna güven (çok + biraz) | %38 (6 + 32) | FE525 |
| Dijital finansal hizmetlerde kendini rahat hisseden | %77 | FE525 |
| OECD/INFE 2023 finansal okuryazarlık skoru (0–100), tüm katılımcılar / OECD | 60 / 63 | OECD/INFE (2023) |
| Asgari hedef skoru (≥70) tutturan, tüm katılımcılar / OECD | %34 / %39 | OECD/INFE (2023) |
| Dijital finansal okuryazarlık skoru, tüm / OECD | 53 / 55 | OECD/INFE (2023) |
| Asgari hedefi tutturanların finansal iyi oluş farkı | +10 puan (dayanıklılık +12 puan) | OECD/INFE (2023) |
| Küresel yetişkin finansal okuryazarlık oranı (2014) | %33 | S&P Global FinLit Survey |

**Neden şimdi?** Proje klasöründeki not (ECB Başkanı Lagarde'nin açıklamalarına dair bir haber metni), hane halkı tasarruflarının sermaye piyasalarına yönlendirilmesi ile finansal okuryazarlığın birlikte ele alınması gerektiğini vurguluyor. Lagarde'nin 22 Kasım 2024 tarihli "Follow the money: channelling savings into investment and innovation in Europe" konuşması bu çerçevenin birincil kaynağıdır. Haber metnindeki sayılar (≈10 trilyon € mevduat, 2031'e kadar yıllık 1,2 trilyon € ilave finansman ihtiyacı, hisse yatırımı yapanlar avro bölgesinde ≈1/3 ve ABD'de ≈2/3) birincil kaynaktan doğrulanamadığı için bu dokümanda analiz girdisi olarak **kullanılmamıştır**. Aynı yönde, Komisyon 30 Eylül 2025'te üye devletlere Tasarruf ve Yatırım Hesapları (SIA) oluşturmalarını tavsiye etti. Uygulama, yeni SIA kullanıcılarının "risk–getiri–çeşitlendirme" bilgisini tarafsız biçimde edinebileceği bir eğitim katmanı olarak konumlanabilir.

---

## 3. İhtiyaç analizi (ülke bazında)

### 3.1 Flash Eurobarometer 525: AB-27 ülke tablosu (%)

| Ülke | Genel yüksek | Genel düşük | Bilgi yüksek | Bilgi düşük | Nüfus 1.1.2025 (milyon) |
|---|---:|---:|---:|---:|---:|
| Hollanda (NL) | 28 | 15 | 43 | 18 | 18,04 |
| İsveç (SE) | 27 | 14 | 34 | 19 | 10,59 |
| Danimarka (DK) | 27 | 16 | 40 | 15 | 5,99 |
| Slovenya (SI) | 27 | 12 | 36 | 15 | 2,13 |
| Almanya (DE) | 24 | 16 | 32 | 22 | 83,58 |
| Lüksemburg (LU) | 23 | 15 | 33 | 24 | 0,68 |
| Estonya (EE) | 23 | 16 | 39 | 13 | 1,37 |
| Avusturya (AT) | 21 | 17 | 28 | 22 | 9,20 |
| Belçika (BE) | 20 | 22 | 30 | 26 | 11,90 |
| Malta (MT) | 20 | 13 | 26 | 19 | 0,57 |
| Slovakya (SK) | 20 | 17 | 27 | 20 | 5,42 |
| Hırvatistan (HR) | 20 | 16 | 24 | 22 | 3,87 |
| İrlanda (IE) | 19 | 17 | 31 | 22 | 5,44 |
| **AB-27** | **18** | **18** | **26** | **24** | **450,38** |
| İtalya (IT) | 18 | 19 | 25 | 26 | 58,93 |
| Fransa (FR) | 17 | 18 | 25 | 25 | 68,64 |
| Çekya (CZ) | 17 | 16 | 25 | 21 | 10,91 |
| Finlandiya (FI) | 17 | 27 | 40 | 11 | 5,64 |
| Macaristan (HU) | 16 | 12 | 22 | 17 | 9,54 |
| Litvanya (LT) | 16 | 19 | 25 | 21 | 2,89 |
| Yunanistan (EL) | 16 | 19 | 19 | 29 | 10,41 |
| Bulgaristan (BG) | 15 | 20 | 20 | 26 | 6,44 |
| Polonya (PL) | 15 | 20 | 20 | 25 | 36,50 |
| Kıbrıs (CY) | 15 | 19 | 19 | 30 | 0,98 |
| İspanya (ES) | 13 | 22 | 19 | 27 | 49,08 |
| Romanya (RO) | 12 | 14 | 13 | 30 | 19,04 |
| Letonya (LV) | 11 | 24 | 20 | 25 | 1,86 |
| Portekiz (PT) | 11 | 19 | 16 | 28 | 10,75 |

*Kaynak: FE525 (genel skor: bilgi + davranış, 0–10; yüksek = 9–10, düşük ≤ 5; bilgi skoru: 0–5 soru, yüksek = 4–5 doğru, düşük = 0–1 doğru). Nüfus: Eurostat, 1 Ocak 2025.*

**Gözlemler**
1. Kuzey–güney/doğu ayrımı belirgin: NL (%28) ile PT ve LV (%11) arasında 17 puanlık fark var.
2. Finlandiya bir aykırı değer: bilgi açısından en iyiler arasında (bilgi düşük %11), ama genel düşük skorda en kötü (%27). Rapor, harcama takibi sorusundaki çeviri sorununa dikkat çekiyor. Bu nedenle FI için "genel düşük" göstergesi temkinle okunmalı.
3. Acil durum birikimi hiç olmayanların payı LV (%26), RO (%25), FI (%25), EL (%24), BG (%23), HU ve PT (%21), HR, CY ve PL'de (%20) %20'nin üzerinde (AB: %16).
4. Emeklilik güveni ("çok" + "biraz" güvenen) Polonya'da %20 ile Hollanda'da %62 arasında değişiyor.

### 3.2 Soru bazında bilgi açığı (AB-27, % doğru) → içerik önceliği

| Kavram (FE525 sorusu) | % doğru | İçerik önceliği |
|---|---:|---|
| Faiz oranı ↑ ⇒ tahvil fiyatı ↓ (S4) | **20** | Çok yüksek |
| Bileşik faiz (S2) | **45** | Çok yüksek |
| Çeşitlendirme (S6) | 56 | Yüksek |
| Enflasyon ve satın alma gücü (S3) | 65 | Orta |
| Risk–getiri ilişkisi (S5) | 66 | Orta |

### 3.3 Demografik açıklar (AB-27, FE525)

| Grup | Genel yüksek | Genel düşük | Bilgi yüksek |
|---|---:|---:|---:|
| Erkek / Kadın | 24 / 13 | 14 / 21 | 34 / 19 |
| 18–24 yaş | 13 | **25** | 18 |
| 25–39 yaş | 16 | 20 | 22 |
| 40–54 yaş | 20 | 18 | 27 |
| 55+ yaş | 20 | 16 | 29 |
| Eğitim: düşük / orta / yüksek | 12 / 16 / 26 | 29 / 19 / 12 | 17 / 23 / 36 |
| Kol işçileri | 12 | – | 17 |

**Çıkarım:** Cinsiyet açığı (bilgi yüksek: 15 puan) ve gençlerdeki düşük düzey (%25 düşük) iki ayrı hedefleme ekseni. Gençler dijital kanala en yakın grup olduğu için en düşük edinme maliyetli segment olması muhtemel **[VARSAYIM]**.

### 3.4 Gençler: PISA 2022 finansal okuryazarlık (15 yaş)

| Ülke | Ortalama skor |
|---|---:|
| Flaman Belçika | 527 |
| Danimarka | 521 |
| Hollanda | 517 |
| Çekya | 507 |
| Avusturya | 506 |
| Polonya | 506 |
| **11 AB katılımcısı ortalaması** | **497** |
| Portekiz | 494 |
| Macaristan | 492 |
| İspanya | 486 |
| İtalya | 484 |
| Bulgaristan | 426 |

*Kaynak: JRC (2025), Şekil 3, OECD (2024) verisi.* AB katılımcılarında öğrencilerin %82'si en az 2. düzeyde, ≈%10'u 5. düzeyde. Sosyo-ekonomik açık AB ortalamasında 92 puan (BG 116, HU 110). JRC'ye göre hiçbir üye devletin müfredatı AB/OECD-INFE yetkinlik çerçevesine açıkça atıf yapmıyor.

**Tutarlılık kontrolü:** PISA'ya katılan 10 AB ülkesinde PISA skoru ile yetişkinlerdeki FE525 "genel yüksek" payı arasındaki korelasyon **r = 0,52**, "bilgi yüksek" payı ile **r = 0,55** (n = 10, `analysis/prioritisation.py`). Gençlerdeki ve yetişkinlerdeki sıralamalar aynı yönde; İspanya, Portekiz ve İtalya her iki ölçüde de AB ortalamasının altında. (n = 10 olduğu için korelasyon yalnızca betimleyici; istatistiksel anlamlılık iddia edilmiyor.)

### 3.5 Ülke öncelik endeksi

**Tanım**

- **İhtiyaç (N):** Üç FE525 göstergesinin z-skorlarının ortalaması: (100 − genel yüksek), genel düşük, bilgi düşük.
- **Ölçek (S):** ln(nüfus × (1 − genel yüksek)) değerinin z-skoru, yani yüksek düzeyde olmayan kişi sayısı. Toplam nüfus, 18+ nüfus yerine vekil olarak kullanıldı.
- **Öncelik:** P = 0,6·N + 0,4·S. Ağırlıklar bir tercihtir; duyarlılık analizi aşağıda.

| Sıra | Ülke | N (z) | Yüksek olmayan kişi (mn) | S (z) | P |
|---:|---|---:|---:|---:|---:|
| 1 | İspanya | 1,15 | 42,7 | 1,45 | **1,27** |
| 2 | Polonya | 0,69 | 31,0 | 1,21 | 0,90 |
| 3 | İtalya | 0,45 | 48,3 | 1,54 | 0,89 |
| 4 | Fransa | 0,36 | 57,0 | 1,67 | 0,88 |
| 5 | Portekiz | 1,06 | 9,6 | 0,34 | 0,77 |
| 6 | Romanya | 0,65 | 16,8 | 0,76 | 0,69 |
| 7 | Yunanistan | 0,79 | 8,7 | 0,27 | 0,58 |
| 8 | Belçika | 0,60 | 9,5 | 0,33 | 0,49 |
| 9 | Bulgaristan | 0,75 | 5,5 | −0,08 | 0,42 |
| 10 | Letonya | 1,34 | 1,7 | −0,97 | 0,42 |
| 11 | Almanya | −0,51 | 63,5 | 1,75 | 0,39 |

*Tam liste: `analysis/prioritisation.py` çıktısı.*

**Duyarlılık:** İhtiyaç ağırlığı 0,8 olduğunda ilk 8: ES, PT, LV, PL, EL, RO, IT, FR. Ağırlık 0,4 olduğunda: ES, FR, IT, PL, DE, RO, PT, EL. **ES, PL, IT, PT, RO, EL üç ağırlık setinin hepsinde ilk 8'de**; İspanya her durumda 1. sırada.

### 3.6 Hedef ülke kararı (öneri)

| Dalga | Ülkeler / dil | Gerekçe |
|---|---|---|
| **Dalga 1 (MVP)** | **İspanya (ES)** + İngilizce (tüm AB'de giriş dili); **Portekiz (PT)** MVP'den hemen sonra | ES: P sırasında 1. ve duyarlılıkta sağlam. PT: ihtiyaç z-skoru en yüksek ülkelerden (1,06), genel yüksek %11 (AB'nin en düşüğü), bilgi düşük %28. İki dilin yapısı birbirine yakın, bu da çeviri ve inceleme maliyetini düşürür [VARSAYIM]. |
| **Dalga 2** | Polonya, İtalya, Romanya, Yunanistan | Dördü de duyarlılık testinde sürekli ilk 8'de; RO bilgi düşük payında AB'nin en kötüsü (%30, CY ile birlikte). EL'de acil durum birikimi olmayanlar %24, yatırım tavsiyesine güven %20. |
| **Dalga 3** | Fransa, Almanya | Ölçek çok büyük (yüksek olmayan kişi: 57,0 mn ve 63,5 mn) ama ihtiyaç DE'de AB ortalamasının altında. B2B ortaklıklarıyla girilmesi daha uygun. |
| Daha sonra | Türkçe (opsiyonel) | Türkiye AB üyesi değil, FE525 kapsamında da değil. Bu dokümanda Türkiye için ihtiyaç verisi kullanılmadı. Dil eklemek teknik olarak kolay (§9). |

---

## 4. Hedef kitle ve personalar

Personalar FE525'teki açıklara dayanır. İsimler kurgusaldır, oranlar kaynaklıdır.

| Persona | Profil | Veri dayanağı (FE525) | Ana ihtiyaç | Giriş modülü |
|---|---|---|---|---|
| **Lucía, 22, Sevilla** | Öğrenci, ilk işini arıyor, mobil öncelikli | 18–24 yaşta genel düşük %25 (en yüksek yaş grubu); ES genel yüksek %13 | Bütçe, enflasyon, ilk birikim | M1, M6 |
| **Ana, 41, Porto** | Çalışan anne, yarı zamanlı | Kadınlarda bilgi yüksek %19 (erkek %34); PT genel yüksek %11; PT'de acil durum birikimi olmayan %21 | Acil durum fonu, borç yönetimi | M3, M4 |
| **Marek, 34, Łódź** | Fabrika çalışanı | Kol işçilerinde genel yüksek %12; PL'de emeklilik güveni %20 (AB'nin en düşüğü) | Emeklilik açığı, bileşik faiz | M5, M6 |
| **Giorgos, 58, Atina** | Emekliliğe yaklaşan küçük esnaf | EL'de tavsiyeye güven %20; acil durum birikimi olmayan %24 | Dolandırıcılıktan korunma, tavsiye ve çıkar çatışması | M2, M9 |
| **Kurum (B2B2C)** | STK, işveren, yetişkin eğitimi merkezi | AB Stratejisi: davranış kuralları ve finansman kanalları | Hazır müfredat + katılımcı ölçümü | Yönetici paneli (Faz 3) |

**Kapsam dışı (MVP):** 18 yaş altı kullanıcılar. Gerekçe: GDPR m.8 kapsamında ebeveyn onayı gereksinimi (§8). PISA verisi gençlere yönelik bir sürüm için ileride kullanılacak.

---

## 5. Öğrenme modülleri: AB/OECD-INFE Finansal Yetkinlik Çerçevesi eşlemesi

Çerçeve (Yetişkinler, 11 Ocak 2022; Çocuk ve Gençler, 27 Eylül 2023) **4 içerik alanı** ve **3 boyuttan** oluşur. Boyutlar: (a) farkındalık, bilgi, anlama; (b) beceri, davranış; (c) özgüven, motivasyon, tutum. Dijital (mavi) ve sürdürülebilir finans (yeşil) yetkinlikleri tüm alanlara yatay olarak işlenmiştir.

| # | Modül | Çerçeve içerik alanı | Kapattığı ölçülmüş açık | Araç (§6) | MVP? |
|---|---|---|---|---|---|
| M1 | Bütçe ve nakit akışı | Para ve işlemler | Harcamaları takip etmeye "tamamen katılan" %49 | Bütçe planlayıcı | Faz 2 |
| M2 | Dijital ödemeler ve dolandırıcılıktan korunma 🔵 | Para ve işlemler | DFL skoru 53/100; asgari hedefi tutturan %29 (INFE) | Senaryo quiz'i | Faz 2 |
| M3 | Acil durum fonu ve tasarruf | Finansları planlama ve yönetme | %16 hiç birikim yok; %49 (18–65) 3 aydan az | **Acil durum fonu hesaplayıcı** | **MVP** |
| M4 | Borç ve kredi: faiz, YMO/APR, geri ödeme | Finansları planlama ve yönetme | Tüketici kredisi sahipliği %14, konut kredisi %20 | Kredi geri ödeme tablosu | Faz 2 |
| M5 | Emeklilik planlaması | Finansları planlama ve yönetme | Emeklilik güveni PL %20 – NL %62; özel emeklilik sahipliği %22 | Emeklilik açığı hesaplayıcı | Faz 2 |
| M6 | Enflasyon, faiz ve bileşik faiz | Risk ve getiri | Bileşik faiz %45, enflasyon %65 doğru | **Bileşik faiz + enflasyon aşınması** | **MVP** |
| M7 | Yatırımın temelleri: risk–getiri, çeşitlendirme, tahvil–faiz ilişkisi 🟢 | Risk ve getiri | Tahvil–faiz %20, çeşitlendirme %56 doğru | **Çeşitlendirme simülatörü (Monte Carlo)** | **MVP** |
| M8 | Sigorta ve risk yönetimi | Risk ve getiri | Hayat dışı sigorta sahipliği %46, hayat sigortası %31 | Karar ağacı | Faz 2 |
| M9 | Finansal ortam: tüketici hakları, tavsiye, çıkar çatışması | Finansal ortam | Tavsiyeye güven %38 (CY %19, EL %20) | Kontrol listesi | Faz 2 |
| M10 | Tasarruf ve Yatırım Hesapları (SIA), sürdürülebilir finans 🟢 | Finansal ortam | Yatırım ürünü sahipliği %24 | Ülke bilgi kartları | Faz 3 |

**Ders formatı (her modül için):** 4–6 mikro ders, her biri en fazla 5 dakika. Her ders şunlardan oluşur: 1 kavram, 1 etkileşimli araç, 2–3 kontrol sorusu, 1 "bu hafta yap" davranış görevi. Böylece çerçevenin üç boyutu (bilgi, davranış, tutum) her derste temsil edilir.

---

## 6. Uygulama özellikleri

### 6.1 Hesaplayıcılar ve simülatörler (formüller açık, sonuçlar yeniden üretilebilir)

| Araç | Girdi | Model |
|---|---|---|
| Bileşik faiz | Anapara P, yıllık oran r, n dönem, düzenli katkı C | FV = P(1+r/m)^{mt} + C·[((1+r/m)^{mt} − 1)/(r/m)] |
| Enflasyon aşınması | Tutar, enflasyon π, yıl t | Reel değer = X / (1+π)^t |
| Acil durum fonu | Aylık zorunlu gider, hedef ay sayısı (3/6), aylık tasarruf | Hedef = gider × ay; süre = ⌈(hedef − mevcut)/tasarruf⌉ |
| Kredi geri ödeme | Tutar, nominal faiz, vade, masraflar | Anüite taksiti A = L·i/(1 − (1+i)^{−n}); YMO, iç verim oranı ile hesaplanır |
| Emeklilik açığı | Yaş, hedef gelir, mevcut birikim, getiri varsayımı | Gerekli birikimin bugünkü değeri ile projeksiyon arasındaki fark |
| Çeşitlendirme simülatörü | Varlık sayısı k, oynaklık σ, korelasyon ρ | Portföy varyansı σ_p² = σ²/k + (1 − 1/k)ρσ²; Monte Carlo ile getiri dağılımı ve en kötü %5'lik dilim |
| Tahvil–faiz | Kupon, vade, piyasa faizi | Fiyat = Σ c/(1+y)^t + F/(1+y)^T; faiz kaydırıcısı |

**İlke:** Tüm araçlar genel ve eğitim amaçlı parametrelerle çalışır. Ürün önerisi veya "şunu al" çıktısı yoktur (§8).

### 6.2 Değerlendirme ve kişiselleştirme
- **Giriş testi (5 soru):** FE525'in bilgi sorularının yapısında ve aynı kavramları ölçen sorular. Kullanıcı sonucunu **AB ortalamasıyla** ve kendi ülkesinin ortalamasıyla karşılaştırır (ör. "Tahvil sorusunu AB'de yalnızca %20 doğru yanıtladı"). Soruların birebir kullanımı için lisans/atıf koşulları ayrıca kontrol edilmeli.
- **Uyarlanabilir yol:** Yanlış cevaplanan kavramlar öncelikli modül olarak önerilir.
- **Son test:** Modül sonunda paralel formda sorularla bilgi kazanımı ölçülür (§10).

### 6.3 Oyunlaştırma (ölçülü)
- XP, seri (streak), rozetler, haftalık davranış görevleri ("bu hafta 3 gün harcama kaydı tut").
- **Yasak alan:** Yatırım veya alım satım işlemini oyunlaştırmayız; kaldıraçlı veya spekülatif ürünlere yönelik içerik ödüllendirilmez.

### 6.4 Diğer
- Çok dillilik (i18n) mimariden itibaren var (§9).
- Çevrimdışı çalışabilen PWA, düşük bant genişliği için hafif sayfalar.
- Erişilebilirlik: WCAG 2.1 AA hedefi (§8).
- Faz 3 (opsiyonel): Yapay zekâ destekli "soru sor" asistanı; içerik dayanaklı, tavsiye vermeyen korkuluklarla ve AI Act şeffaflık yükümlülüklerine uygun şekilde.

---

## 7. Rekabet ve konumlanma (nitel)

Pazarda ulusal merkez bankası ve bakanlık portalları, banka uygulamaları ve ticari "finfluencer" içerikleri bulunuyor. Bu dokümanda rakip pazar payı verisi **toplanmadı**; bu nedenle nicel karşılaştırma yapılmadı. Konumlanma hipotezi şöyle:
1. **Tarafsız:** Ürün satmaz, reklam almaz. FE525'te yatırım tavsiyesine güven %38; bu güven açığı tarafsız bir aktör için alan açıyor.
2. **Ölçülebilir:** Kullanıcı AB baz değerine karşı kendini görür; kurumlar etkiyi görür.
3. **Pan-Avrupa ve çok dilli:** AB Stratejisi'ndeki davranış kuralları ve fon kanallarıyla uyumlu.

---

## 8. Mevzuat ve uyum notları

> Bu bölüm hukuki görüş değildir; yayın öncesinde AB hukuku alanında bir avukatın incelemesi önerilir.

| Alan | Kural | Ürün kararı |
|---|---|---|
| **Yatırım tavsiyesi (MiFID II, 2014/65/AB)** | "Yatırım tavsiyesi", belirli bir finansal araca ilişkin **kişisel öneri** olarak tanımlanır ve yetki gerektirir. | Uygulama yalnızca genel eğitim verir: belirli ürün, ihraççı veya fon adı önerilmez; hesaplayıcılar varsayımsal parametrelerle çalışır. Her araçta "eğitim amaçlıdır, tavsiye değildir" uyarısı bulunur. |
| **Kişisel veri (GDPR, 2016/679)** | Veri minimizasyonu; amaç sınırlaması; çocuklar için m.8 (dijital onay yaşı 16, üye devletler 13'e kadar indirebilir). | MVP: **hesap yok, kişisel veri yok**; ilerleme tarayıcıda yerel olarak tutulur. Analitik çerezsiz ve toplulaştırılmış olur. Faz 2'de hesaplar AB bölgesinde barındırılır, açık rıza alınır, gizlilik politikası yayımlanır. 18 yaş altı MVP kapsamı dışında. |
| **Erişilebilirlik (European Accessibility Act, 2019/882)** | Bankacılık hizmetleri ve e-ticaret gibi hizmetleri 28 Haziran 2025'ten itibaren kapsar. Mikro işletmeler (<10 çalışan ve ciro/bilanço <2 mn €) hizmet yükümlülüklerinden muaftır. Uygulamada EN 301 549 → WCAG 2.1 AA referans alınıyor. | Eğitim uygulaması büyük olasılıkla doğrudan kapsamda değil, ancak **WCAG 2.1 AA** hedefi benimsenir: kamu fonu başvurularında ve B2B satışta avantaj sağlar. |
| **Tüketici koruma / haksız ticari uygulamalar** | Yanıltıcı sunum yasağı. | Getiri örnekleri hem iyi hem kötü senaryoyla gösterilir; geçmiş getiri garanti gibi sunulmaz. |
| **AB davranış kuralları (Strateji, 2027'ye kadar)** | Özel ve kâr amacı gütmeyen sağlayıcılar için gönüllü kurallar. | Yayımlandığında erken imzacı olmayı hedefle. |
| **Yapay zekâ (AI Act)** | Sohbet asistanlarında kullanıcıya YZ ile etkileşimde olduğunu bildirme yükümlülüğü. | Yalnızca Faz 3'te YZ asistanı eklenirse geçerli. |

---

## 9. Teknik mimari (kod bilmeyen kurucu için sade yığın)

**İlke:** Tek kod tabanı, ücretsiz katmanla başlama, Claude'un yazabileceği ve sizin yalnızca önizleme linkine bakarak onaylayabileceğiniz bir akış.

| Katman | Seçim | Neden |
|---|---|---|
| Uygulama | **Next.js (React, TypeScript)** + PWA | Web ve mobilde tek kod; uygulama mağazası onayı gerekmez; geniş topluluk. |
| İçerik | **MDX dosyaları** (`content/{dil}/{modül}/`) | Dersler Markdown ile yazılır; çevirmenler kod bilmeden düzenleyebilir; GitHub'da sürümlenir. |
| Çok dillilik | `next-intl` | Dil yolları (`/es/...`, `/pt/...`); yeni dil = yeni çeviri dosyası. |
| Stil ve erişilebilirlik | Tailwind CSS + erişilebilir bileşenler | WCAG 2.1 AA'ya ulaşmayı kolaylaştırır. |
| Barındırma | **Vercel** (her PR için önizleme linki) | Her değişikliği tarayıcıda görüp onaylayabilirsiniz. |
| Veritabanı / kimlik doğrulama (Faz 2) | **Supabase**, AB bölgesi | Postgres + giriş sistemi; GDPR için veri AB'de kalır. |
| Analitik | Çerezsiz, gizlilik odaklı bir araç (ör. Plausible veya kendi sunucumuzda) | Çerez banner'ı yükü yok. |
| Test | Vitest (hesaplayıcı formülleri) + Playwright (sayfa akışları) | Formüllerin doğruluğu otomatik olarak kontrol edilir. |

*Fiyatlandırma ve ücretsiz katman koşulları sağlayıcılar tarafından değiştirilebilir; hesap açılırken güncel koşullar kontrol edilmeli.*

**Çalışma akışınız:** (1) Claude bir dal ve PR açar → (2) Vercel önizleme linki oluşur → (3) Siz linke girip yorum yazarsınız → (4) Onaylarsanız PR birleştirilir ve site güncellenir. Bu akışta komut satırı kullanmanız gerekmez.

---

## 10. KPI'lar ve etki ölçümü

### 10.1 KPI ağacı

| Düzey | KPI | Tanım | MVP hedefi (ilk 3 ay) |
|---|---|---|---|
| Erişim | Aktif kullanıcı (aylık) | Ayda ≥1 ders tamamlayan | Senaryo tablosuna bakınız (§10.3) |
| Katılım | Giriş testinden derse geçiş | Testi bitirip ≥1 ders başlatan pay | [VARSAYIM] ≥ %40 |
| Katılım | Modül tamamlama | Başlatılan modüllerden bitirilen pay | [VARSAYIM] ≥ %30 |
| Tutunma | D30 tutunma | 30. günde geri dönen pay | [VARSAYIM] ≥ %15 |
| **Çıktı (bilgi)** | Kavram başına doğru yanıt farkı | Son test − ön test; FE525 baz değerine karşı (ör. tahvil %20, bileşik faiz %45) | Tahvil ve bileşik faiz kavramlarında ≥ +20 puan [VARSAYIM] |
| **Sonuç (davranış)** | Beyana dayalı davranış | Harcama takibi, acil durum fonu hedefi belirleme (FE525 sorularıyla aynı ifadeler) | 30 günlük takipte artış |
| Kalite | Erişilebilirlik | Otomatik WCAG denetiminde kritik hata | 0 |

Hedefler kalibrasyon verisi olmadan konulduğu için **[VARSAYIM]** olarak işaretlendi; pilotun ilk 4 haftasından sonra güncellenecek.

### 10.2 Etki değerlendirme tasarımı

- **Kanıt tabanı:** 76 randomize deneyi ve 160.000'i aşkın bireyi kapsayan meta-analiz, finansal eğitimin bilgi ve davranış üzerinde pozitif nedensel etkisi olduğunu, bu etkinin diğer alanlardaki eğitim müdahaleleriyle benzer büyüklükte olduğunu buluyor (Kaiser, Lusardi, Menkhoff ve Urban, 2022, *JFE* 145(2)).
- **Tasarım 1 (ürün içi A/B):** Kullanıcılar rastgele iki gruba ayrılır (ör. simülatörlü ders ile salt metin ders); birincil çıktı son test skoru (SD cinsinden).
- **Güç hesabı (α = 0,05, iki yönlü; güç = 0,80):** grup başına n = 2(z₀.₉₇₅ + z₀.₈₀)²/d².
  - d = 0,20 SD → grup başına **393** kişi (toplam 786)
  - d = 0,10 SD → grup başına **1.570** kişi (toplam 3.140)
  - (d değerleri senaryodur, literatürden alınmış nokta tahminleri değildir.)
- **Tasarım 2 (ülke/partner açılışı):** Kademeli açılış ile farkların farkı (DiD, olay çalışması): Y_{it} = α_i + λ_t + β·D_{it} + ε_{it}. Partner kurumlar kademeli olarak eklenerek "erken ve geç katılan" karşılaştırması yapılır.
- **Dış kıyas:** 2027 Flash Eurobarometer, ülke düzeyinde makro bağlam sağlar. Uygulamanın ülke ortalamasını değiştirmesi beklenmez; ölçüm, kullanıcı düzeyindedir.

### 10.3 Kullanıcı projeksiyonu: Bass yayılım modeli (senaryo, tahmin değil)

N(t) = m · (1 − e^{−(p+q)t}) / (1 + (q/p)·e^{−(p+q)t}); t aylık.

- **Pazar tabanı (Dalga 1):** ES ve PT'de yüksek okuryazarlık düzeyinde olmayan kişi sayısı = 49,08 mn × 0,87 + 10,75 mn × 0,89 = **52,27 mn** (toplam nüfus bazında). Yetişkin payı α = 0,80 **[VARSAYIM; Eurostat demo_pjangroup ile güncellenecek]** → **41,8 mn**.
- **Dalga 1 + 2 (ES, PT, PL, IT, RO, EL):** aynı yöntemle 157,1 mn → yetişkin 125,7 mn.

| Senaryo [VARSAYIM] | Pazar potansiyeli m (tabanın %'si) | p (aylık) | q (aylık) | 6. ay | 12. ay | 24. ay | 36. ay |
|---|---|---:|---:|---:|---:|---:|---:|
| Düşük | %0,25 → 104.530 | 0,002 | 0,03 | 1.365 | 2.972 | 7.040 | 12.456 |
| Baz | %1 → 418.120 | 0,004 | 0,05 | 11.525 | 26.451 | 68.709 | 128.454 |
| Yüksek | %2 → 836.240 | 0,008 | 0,08 | 49.731 | 121.774 | 332.612 | 563.768 |

*Kümülatif kayıtlı/aktif olmuş kullanıcı sayısı, yalnızca Dalga 1. Benimsemenin zirve yaptığı ay t\* = ln(q/p)/(p+q): düşük 84,6, baz 46,8, yüksek 26,2.*

**Kalibrasyon planı:** İlk 3–6 aylık gerçek kullanıcı serisiyle (m, p, q) doğrusal olmayan en küçük kareler (NLS) yöntemiyle tahmin edilecek. Bu tablo o noktada gerçek veriyle değiştirilecek. Partner kanalları (STK, işveren) p katsayısını, tavsiye ve paylaşım ise q katsayısını yükseltir; ürün kararları bu iki katsayı üzerinden izlenecek.

---

## 11. Gelir modeli ve finansman

| Kaynak | Ayrıntı (doğrulanmış) | Uygunluk |
|---|---|---|
| **Erasmus+ KA210 (küçük ölçekli ortaklık)** | Götürü hibe **30.000 € veya 60.000 €**; en az 2 farklı ülkeden 2 kuruluş; süre 6–24 ay; son başvuru **9 Mart, 12:00 (Brüksel)** (opsiyonel ikinci tur 5 Ekim); yetişkin eğitimi alanı dahil; başvuru, başvuranın ülkesindeki Ulusal Ajansa yapılır. | **Yüksek.** İlk hedef: ES veya PT'den bir yetişkin eğitimi kuruluşu ile ortaklık. |
| **Erasmus+ KA220 (işbirliği ortaklığı)** | Götürü hibe **120.000 €, 250.000 € veya 400.000 €**; en az 3 ülkeden 3 kuruluş; 12–36 ay; başvuran kuruluşun en az 2 yıl önce kurulmuş olması gerekir. | Orta vadede. Başvuracak tüzel kişiliğin yaşı kısıt olabilir; köklü bir ortak koordinatör olabilir. |
| **ESF+, Tek Pazar Programı, TSI** | AB Stratejisi'nin finansal okuryazarlık için işaret ettiği kanallar. Komisyon, finansman kanallarını listeleyen bir web sitesini 2026'nın 4. çeyreğinde açacak. | Ulusal ve bölgesel çağrılar takip edilecek. |
| **Digital Europe ve ulusal programlar** | Bu dokümanda çağrı koşulları doğrulanmadı. | Doğrulanacak. |
| **B2B lisans** | İşverenler, STK'lar, yetişkin eğitimi merkezleri için kurumsal panel ve raporlama. | Faz 3. |
| **Banka ve sigorta sponsorluğu** | Yalnızca tarafsızlık şartıyla: ürün yerleştirme yok, içerik bağımsızlığı sözleşmeyle güvence altında. | Koşullu. Güven açığı (%38) nedeniyle itibar riski var. |

**Tavsiye:** Çekirdek içerik ve araçlar kalıcı olarak ücretsiz kalır (kamu yararı konumlanması ve hibe uygunluğu için). Gelir, kurumsal panel ve hibelerden elde edilir.

**Takvim notu:** 9 Mart son başvuru tarihi, MVP'nin çalışan bir demo olarak başvuruya eklenebilmesi için zamanlama açısından uygundur. Programme Guide'ın ilgili yıl sürümü başvuru öncesi tekrar kontrol edilmeli.

---

## 12. Aşamalı MVP planı

### Faz 0: Kurulum (1. hafta)
- [ ] Next.js + TypeScript + Tailwind iskeleti, `next-intl` (EN, ES)
- [ ] Vercel bağlantısı (her PR için önizleme linki) — **sizin için tek seferlik adım:** Vercel'e GitHub ile giriş yapıp depoyu içe aktarmak (≈5 dakika, adım adım tarif edilecek)
- [ ] CI: lint + birim testleri (GitHub Actions)
- [ ] Gizlilik ve "eğitim amaçlıdır, tavsiye değildir" sayfaları

### Faz 1: MVP (2.–4. hafta) → **halka açık beta**
- [ ] Ana sayfa + 5 soruluk giriş testi + AB/ülke karşılaştırma ekranı (FE525 verisi gömülü)
- [ ] **M6** Enflasyon ve bileşik faiz (4 ders) + bileşik faiz ve enflasyon hesaplayıcıları
- [ ] **M7** Risk–getiri, çeşitlendirme, tahvil–faiz (5 ders) + çeşitlendirme simülatörü + tahvil fiyat kaydırıcısı
- [ ] **M3** Acil durum fonu (3 ders) + acil durum fonu hesaplayıcı
- [ ] Yerel ilerleme (hesap yok), XP ve rozetler
- [ ] Çerezsiz analitik; ön/son test olaylarının kaydı
- [ ] WCAG 2.1 AA otomatik denetimi
- [ ] Hesaplayıcı formülleri için birim testleri

**Başarı ölçütü:** Beta'da ≥ 200 kullanıcının ön ve son testi tamamlaması (A/B öncesi ön veri ve varyans tahmini için) **[VARSAYIM]**.

### Faz 2: Genişleme (5.–10. hafta)
- [ ] Portekizce, ardından Dalga 2 dilleri (PL, IT, RO, EL): çeviri Claude tarafından yapılır, **ana dili konuşan bir incelemeci** tarafından onaylanır
- [ ] M1, M2, M4, M5, M8, M9 modülleri
- [ ] Supabase (AB bölgesi) ile isteğe bağlı hesap ve cihazlar arası senkronizasyon
- [ ] İlk ürün içi A/B testi (§10.2)
- [ ] Pilot partner (ES veya PT'de bir yetişkin eğitimi kuruluşu veya STK)

### Faz 3: Ölçek ve finansman (3.–6. ay)
- [ ] Erasmus+ KA210 başvurusu (9 Mart tarihli çağrı)
- [ ] Kurumsal panel (grup ilerlemesi, anonim toplu raporlar)
- [ ] M10 (SIA ve sürdürülebilir finans), ülkeye özel bilgi kartları
- [ ] Opsiyonel YZ asistanı (tavsiye vermeyen korkuluklarla)
- [ ] Bass parametrelerinin gerçek veriyle yeniden tahmini; KPI hedeflerinin güncellenmesi

### Hemen başlayabilecek Sprint 1 iş listesi
1. `app/` iskeleti + i18n + tasarım sistemi (renkler, tipografi, erişilebilir bileşenler)
2. `lib/finance/` altında saf fonksiyonlar: `compound()`, `realValue()`, `emergencyFund()`, `bondPrice()`, `portfolioVariance()` ve her biri için testler
3. `content/en/m6/*.mdx` ve `content/es/m6/*.mdx`: ilk 4 ders
4. Giriş testi bileşeni + FE525 karşılaştırma verisi (`data/fe525.json`)
5. Vercel önizleme ve ilk beta yayını

---

## 13. Kaynakça

1. European Commission (2023). *Flash Eurobarometer 525: Monitoring the level of financial literacy in the EU.* Saha çalışması 29 Mart – 5 Nisan 2023, Ipsos, n = 26.139. doi:10.2874/956514. Okunan kopya: https://cdn.edupedu.ro/wp-content/uploads/2023/07/Monitoring_the_level_of_financial_literacy_FL525_report_en.pdf
2. European Commission (2025). *Communication on a Financial Literacy Strategy for the EU*, COM(2025) 681 final, 30.9.2025. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52025DC0681
3. European Commission (2025). *EU to boost financial literacy and investment opportunities for citizens* (haber, 30.9.2025). https://commission.europa.eu/news-and-media/news/eu-boost-financial-literacy-and-investment-opportunities-citizens-2025-09-30_en
4. OECD (2023). *OECD/INFE 2023 International Survey of Adult Financial Literacy.* 39 ülke ve ekonomi, n = 68.826 (18–79 yaş). Okunan kopya: https://www.fin.ee/sites/default/files/documents/2023-12/OECD-INFE-2023-International-Survey-of-Adult-Financial-Literacy.pdf
5. Agasisti, T. ve Iannotta, G. (2025). *Advancing financial literacy in the EU: challenges, opportunities, and actionable approaches.* JRC, doi:10.2760/2981368. https://publications.jrc.ec.europa.eu/repository/bitstream/JRC141053/JRC141053_01.pdf (PISA 2022 verisi: OECD, 2024, *PISA 2022 Results (Volume IV)*, doi:10.1787/5a849c2a-en)
6. European Commission & OECD-INFE (2022). *Financial competence framework for adults in the EU* (11.1.2022); (2023) *… for children and youth in the EU* (27.9.2023). https://finance.ec.europa.eu/consumer-finance-and-payments/financial-literacy_en
7. Klapper, L., Lusardi, A. ve van Oudheusden, P. (2015). *S&P Global FinLit Survey* (2014 saha çalışması, 140+ ülke, 150.000+ yetişkin). https://gflec.org/initiatives/sp-global-finlit-survey/ ; https://news.gallup.com/poll/186680/two-three-adults-worldwide-financially-illiterate.aspx
8. Eurostat (2025). *EU population increases for the 4th consecutive year* (1.1.2025: 450,4 mn). https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20250711-1 ; ülke değerleri: Eurostat verisine dayanan tablo, https://en.wikipedia.org/wiki/List_of_European_Union_member_states_by_population
9. Lagarde, C. (2024). *Follow the money: channelling savings into investment and innovation in Europe*, 22.11.2024. https://www.ecb.europa.eu/press/key/date/2024/html/ecb.sp241122~fb84170883.en.html
10. Kaiser, T., Lusardi, A., Menkhoff, L. ve Urban, C. (2022). Financial education affects financial knowledge and downstream behaviors. *Journal of Financial Economics*, 145(2), 255–272. doi:10.1016/j.jfineco.2021.09.022
11. European Commission. *Erasmus+ Programme Guide*: Small-scale partnerships; Cooperation partnerships. https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/small-scale-partnerships ; https://erasmus-plus.ec.europa.eu/programme-guide/part-b/key-action-2/cooperation-partnerships
12. Directive (EU) 2019/882 (European Accessibility Act), CELEX:32019L0882; uygulama özeti: https://www.deque.com/accessibility-compliance/european-accessibility-act-eaa/
13. Proje Drive klasörü: "Scanned_20261202-1153.pdf" (Lagarde açıklamalarına ilişkin haber metni; birincil kaynakla doğrulanamayan sayılar analizde kullanılmadı).

### Doğrulanması gereken açık noktalar
- OECD/INFE 2023 ülke tabloları (Ek D): AB katılımcıları için bilgi, davranış ve tutum skorları
- 18+ nüfus (Eurostat `demo_pjangroup`): α parametresinin yerine konacak
- FE525 sorularının birebir kullanımına ilişkin lisans ve atıf koşulları
- İlgili yılın Erasmus+ Programme Guide'ı ve Ulusal Ajans önceliklerinin kontrolü
