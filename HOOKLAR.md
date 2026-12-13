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

### 13 Aralık 2026 (pazar döngüsü, öneri)

- **En çok görülen 3 gönderi (6–12 Aralık):** #209 "İlk buluşma iyi gidiyordu. Sonra çorbayı şapırdatarak içti 😬"
  (453, sahne, Akşam Notu 21:00, *the ick*; 1 repost, 1 alıntı) · #475 "Bir gün tişört, ertesi gün mont... İngilizcede
  bunun bir adı var" (65, merak, *weather whiplash*) · #202 "Eskiden “spill the beans” derlerdi..." (60, merak, eskisi →
  yenisi: *spill the tea*).
- **Neden tuttular:** Üçü de metin. #209 iki kısa cümlelik ilişki sahnesi + Gen Z kelimesi + herkesin cevabı olan soru
  ("Sana en hızlı ick veren şey ne?"); repost ve alıntıyla takipçi dışına çıktı, haftanın medyanının (11) 40 katı.
  #475 o hafta herkesin yaşadığı bir şeye ad koydu (kaynak Cambridge). #202 okulda öğrenilenle bugün duyulanı
  karşılaştırdı, "çay ülkesi" esprisiyle Türkçeye bağladı.
- **En çok görülen yanıt:** YDS'ye çalışan birine "Bal olmasa da arı gibi çalışan kazanıyor 😄 Mart YDS'ye (28 Mart)..."
  (1.676 görüntülenme, 12 beğeni); ikincisi de YDS: "İlk adım: çıkmış bir YDS'yi süre tutarak çöz..." (455). Somut
  tarih + tek bir ilk adım.
- **En zayıf:** #197 (1, hata, Sesli Görev) · #192 (3, soru, Goof'un pazar hikâyesi) · #474 (3, soru). 7 Aralık hesabın
  en düşük günüydü (227 görüntülenme), o gün çıkan 5 gönderinin hiçbiri 8'i geçmedi. #197'nin kancası soyuttu, #192'nin
  öğrettiği cümle A1 düzeyindeydi.
- **Biçim ve link:** Son 14 günde medyan metin 21, carousel 12, video 6 (video kuralı çıkmadı: ortalama beğeni 0,6 >
  0,4). Aynı 11:00 saatinde metin "Bunu biliyor muydun?" 37, carousel 13. Zincir #188: 16 görüntülenme; istatistikteki
  5 "yorum" botun kendi zincir parçaları (Threads ana gönderinin yanıt sayısına alt yanıtları da katıyor), gerçek yorum
  yok. İlk yorumdaki ve zincir sonundaki linkler 0 tıklama; haftanın 4 App Store tıklamasının 4'ü profil linkinden.
- **Gelecek haftaya taşınan (öneri, `plan/hafta_2026-12-14.py`):** 11:00 carousel slotları kazananlara çevrildi: #456
  en iyi yanıttan YDS gönderisi, #457 #209 kalıbında "situationship", #458 Erasmus sözlüsü zinciri (haftanın tek
  zinciri, link son parçada). 8 açılış yeniden yazıldı (#224, #225, #228, #230, #232, #237, #479, #249): seri adıyla
  açılan, 90 karakteri aşan, soyut ya da haftanın üçüncü "adı var" açılışı. Videolar 4'te kaldı.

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
