# LINGOOF kanca dosyası

Gönderinin ilk satırı kancadır: okur Threads'te ilk satırda durur ya da kaydırıp geçer. Bu dosya kancanın nasıl
yazılacağını, bizde neyin işe yaradığını ve her pazar öğrendiklerimizi tutar. Önce `MARKA.md` okunur, sonra bu dosya.

**Kural (plan denetimi uygular):** Seri adı tek başına ilk satır olamaz ("Cuma modu 🥱", "Bunu biliyor muydun? 📝").
Her gönderide `hook_tipi` alanı vardır. Seri adı gerekirse ilk satırın devamına ya da sona imza olarak yazılır.

## Yöntem: önce 10 kanca

1. Gönderinin tek öğretim noktasını bir cümleyle yaz (ör. "“I'm beat” = çok yorgunum, “beat” burada sıfat").
2. En az 4 farklı tipten **10 kanca** yaz (tipler aşağıda).
3. Her birini 5 soruyla puanla (her evet 1 puan):
   - İlk 90 karakterde mi, tek satırda mı?
   - Somut mu: isim, sayı, sahne ya da İngilizce ifade var mı?
   - Okurun hayatından mı: mülakat, Erasmus, Work & Travel, sınav, mesajlaşma, dizi, iş?
   - Merak boşluğu ya da net bir fayda var mı (cevabı tamamen vermeden)?
   - Doğru mu, abartısız mı, `ICERIK_STANDARDI.md`'ye uygun mu?
4. En yüksek puanlıyı seç. Eşitlikte son 14 günde daha iyi giden tipi seç (`haftalik.py` › Kanca tipine göre).
5. `hook_tipi` alanını yaz. Aynı hafta içinde tek bir tipi 12'den fazla kullanma ki tipler karşılaştırılabilsin.

## Kanca tipleri (`hook_tipi`)

| Tip | Ne yapar | Örnek (planımızdan) |
|---|---|---|
| sahne | Okuru gerçek bir ana koyar | Otel resepsiyonu. Valizler elinde, sıra sende 🏨 |
| soru | Okura doğrudan soru sorar | İngilizce CV'ne “Turkey” mi yazıyorsun, “Türkiye” mi? |
| hata | Yaygın bir hatayı ya da yanlış anlamayı yakalar | “right now” her zaman “şu an” demek değil |
| merak | Şaşırtan bilgi, merak boşluğu | İngilizler “Saçmalık!” derken farkında olmadan Türkçe bir kelime kullanıyor |
| liste | Sayılı fayda vaadi | Kamera açıkken lazım olan 5 cümle 💻 |
| fayda | Sayısız, net fayda ya da "kaydet" | YDS ya da YÖKDİL'e 2027'de gireceksen takvimi kaydet |
| karşıt | Yaygın inanışa karşı çıkar | Kelime değil, kalıp topla 🧩 |
| duygu | Tanıdık bir his, itiraf | Okulda yıllarca İngilizce gördün ama konuşurken donuyorsan doğru yerdesin |
| etiket | Yalnızca seri adı (eski düzen) | Kullanılmaz; yalnızca geçmiş verideki karşılaştırma için |
| diğer | Özel gün ya da duyuru | 25 Aralık: bugün Christmas |

## Bizde kanıtlanmış açılışlar (30 Kasım verisi)

Kendi gönderilerimizin en çok görülenleri:

| # | Görüntülenme | İlk satır | Ders |
|---:|---:|---|---|
| 23 | 1.179 | Bunu biliyor muydun? 🤓 → *Bazı kelimeler İngilizceye Türkçeden geçmiş* | Asıl kanca ikinci satırdaydı: Türkçe ile İngilizcenin kesişimi. Şimdi bu tür bilgi ilk satıra yazılıyor. |
| 61 | 718 | Otel resepsiyonu. Valizler elinde, sıra sende 🏨 | Tek cümlelik sahne, okur kendini orada görüyor |
| 12 | 643 | Kelime değil, kalıp topla 🧩 | Kısa, karşıt bir öğüt |
| 134 | 308 | Yazıldığı gibi okursan karşındakini bir an düşündüren üç kelime 😄 | Sayı + merak |
| 5 | 203 | Barista “How are you?” diye soruyor, ağzından otomatik çıkıyor... | Herkesin yaşadığı refleks |

Başkalarının gönderilerine yazdığımız yanıtların en çok görülenleri (yanıtlar hesabın görüntülenmesinin ~%87'sini getiriyor):

| Görüntülenme | Açılış | Ders |
|---:|---|---|
| 3.164 | Sıfırdan YouTube ile başlamak çok iyi bir... | İlgi gören gönderide erken ve somut yanıt |
| 1.027 | Bunun bir adı bile var: code-switching = ... | "Bunun bir adı var" kalıbı: merak + bilgi. Gönderilerde de kullanılıyor |
| 242 | A1'i bitirmek harika, tebrikler 🎉 A2'ye... | Kişinin başarısına somut tepki |

Bu iki listeden çıkan desen: **Türkçe ile İngilizcenin kesiştiği yer** (Türkçeden geçen kelimeler, code-switching,
plaza Türkçesi) ve **tek cümlelik gerçek sahne** en çok okunan iki şey.

## Yapma

- Seri adıyla, "Harika bir soru!" gibi genel bir cümleyle ya da yalnızca emojiyle açmak.
- Cevabı ilk satırda tamamen vermek (merakı öldürür); cevap ikinci satırda, spoiler'da ya da zincirde.
- Yalan aciliyet, abartı ("herkes yanlış biliyor"), uydurma sayı.
- Aynı kalıbı aynı hafta içinde ikiden fazla kullanmak ("... dondun mu?", "... bunun bir adı var").

## Zincir şablonu (Nasıl Yapılır?, Buradan başla)

Ana gönderi kanca + vaat ("5 adım 👇"), her adım ayrı parça (bir öğretim noktası + bir örnek), son parça özet ya da
görev. Link yalnızca son parçada ve o gün başka linkli gönderi yoksa. `posts.json` › `chain` alanı; bot parçaları
sırayla ekler, Threads 1/7, 2/7... diye gösterir. Haftada 1–2 zincir; pazar döngüsü sonucuna göre artırır ya da azaltır.

## Kazananlar günlüğü

Pazar döngüsü her hafta buraya ekler: en iyi 3 gönderi ve neden tuttukları (kanca, biçim, konu), en iyi yanıt,
gelecek haftaya ne taşındı. En yeni en üstte.

### 20 Aralık 2026 (pazar döngüsü, öneri)

- **En çok görülen 3 gönderi (12–19 Aralık):** #417 "Neden geç kaldığını anlattın. İngiliz ekip arkadaşın tek cümle
  kurdu: “Fair enough.” 🤝" (72, sahne, anket, 13:00) · #225 "Haftanın sesli görevi 🎬 Dizi izleyerek İngilizce konuşma
  pratiği nasıl yapılır?" (33, fayda, 21:00) · #415 "Work & Travel'da ilk vardiyan bitiyor. Müdürün: “You can clock
  out now.” ⏰" (28, sahne, anket, 13:00).
- **Neden tuttular:** İki anket aynı kalıpta: tek cümlelik iş sahnesi + yerlinin, kelimesi kelimesine çevrilince
  yanıltan tek ifadesi + "Sence ne demek istiyor?" + cevap ilk yorumda. Oy tek dokunuş; 13:00 son 14 günün en zayıf
  saati (medyan 7) olduğu hâlde haftanın medyanının (12) 6 ve 2 katı. #225 aranan bir soruya ("konuşma pratiği nasıl
  yapılır?") 4 numaralı adımla cevap verdi, haftanın temasıyla (dizi) aynı. Oranda en iyisi #226 "Sorry, what?" →
  “Never mind.” (24, 2 beğeni): herkesin yaşadığı küçük an + espri.
- **En çok görülen yanıt:** "B1'den C1'e geçişte asıl fark kelime sayısı değil, düşünceni..." (1.006 görüntülenme):
  yaygın inanışa karşı çıkan ve soruya ilk cümlede cevap veren açılış; ikinci ve üçüncü yanıt da (774, 541) ilk
  cümlede cevap veriyor. 67 yanıt 5.829 görüntülenme aldı ama 17 beğeni (önceki hafta 58): görülüyor, az beğeniliyor.
- **En zayıf:** #414 (4, video, "Uygulamadan bir sahne." reklam gibi açılış, cevap metinde) · #416 (4, video) · #216
  (5, "slay": ilk satırda İngilizce ifade yok, masal çerçevesi okurun hayatından uzak).
- **Biçim ve link:** Son 14 günde medyan anket 28 (3), zincir 18 (1), metin 16 (49), carousel 16 (7), video 5 (8);
  VİDEO KURALI çıktı. Tüm zamanlarda 15 videonun hiçbiri 12'yi geçmedi, 17 anketin medyanı 27. Carousel'ın medyanı
  metinle aynı ama hiçbiri 22'yi geçmedi. Zincir #188'in "yorum"ları kendi parçalarımız; başkalarından gelen yorum
  iki haftadır 0. Haftanın 9 App Store tıklaması: 5 profil linki, 3 sabit #500, 1 #451'in ilk yorumu; zincir sonu ve
  diğer ilk yorumlar 0. Tıklamayı profil getiriyor, profili yanıtlar.
- **Gelecek haftaya taşınan (öneri, `plan/hafta_2026-12-21.py`):** #422 ve #428 videoları kazanan anket kalıbına
  çevrildi (“flatmate”, “Quite good.”), video 2'ye indi. #483 ("Xmas") en iyi yanıttan "B1'den C1'e geçişte asıl fark
  kelime sayısı değil" gönderisi oldu (karşıt, seri "Yanıttan Gönderi"). 7 açılış yeniden yazıldı (#250, #253, #260,
  #264, #268, #273, #461): 90 karakteri aşan, seri adıyla başlayan, duyuru gibi ya da genel açılanlar. Zincir tek
  (#261, link son parçada). Hafta: 8 kanca tipi, sahne 12, merak 8.

### 30 Kasım 2026 (başlangıç)

- **En çok görülen 3 gönderi (23–29 Kasım):** #138 "İngilizce mülakatlar genelde bu cümleyle..." (112, sahne, iş/mülakat) ·
  #148 "Online toplantıdasın. Ekip arkadaşın..." (63, sahne, iş) · #154 "Plaza Türkçesindeki “Size dönüş yapacağım”ın
  İngilizce atası..." (58, merak, Türkçe × İngilizce).
- **En çok görülen yanıt:** "Bunun bir adı bile var: code-switching" (1.027 görüntülenme, 14 beğeni).
- **En zayıf:** #400 Goof videosu (3), #146 ana metinde link (4), #152 Thanksgiving (9).
- **Neden:** Mülakat ve iş sahneleri ile Türkçe × İngilizce kesişimi tutuyor; video ve yabancı özel günler tutmuyor.
- **Gelecek haftaya taşınan:** 37 açılış kancayla yeniden yazıldı, #188 ve #261 zincire çevrildi, yeni sabit gönderi #501.

## Dışarıdan desenler (nabız)

Pazar döngüsü, nişte (Türkçe İngilizce öğrenme) son hafta ilgi gören gönderilerin **desenini** kendi sözleriyle buraya
yazar: konu, kanca tipi, yaklaşık beğeni ve yanıt sayısı. Depo herkese açık olduğu için kullanıcı adı, link ve
başkalarının cümleleri yazılmaz; hiçbir gönderi kopyalanmaz.
