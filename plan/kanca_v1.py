#!/usr/bin/env python3
"""Aralık planına kanca, zincir ve yeni sabit gönderi (1 Aralık 2026).

Neden: @creatortadeaas'ın "0'dan 30 bine" thread'indeki yöntem (marka + kanca dosyası, kanca önce, haftalık
döngü) bizim veriyle karşılaştırıldı. Bulgular (insights.md, 30 Kasım):
- Kalan 152 gönderinin 33'ü yalnızca seri adıyla açılıyordu ("Bunu biliyor muydun? 📝", "Cuma modu 🥱",
  "Goof'un günlüğü 💜"). Okur ilk satırda karar verdiği için kanca ikinci satırda kalıyordu.
- Hangi kancanın işe yaradığı ölçülmüyordu; gönderilerde kanca tipi yoktu.
- Son 7 günde ~5.900 hesap görüntülenmesi 6 takipçi getirdi. Sabitlenmiş gönderi bir saat çizelgesiydi.

Bu betik:
1. Seri adıyla açılan 33 gönderiyi ve ilk satırı zayıf 4 gönderiyi (#173, #196, #197, #201) kancayla açar.
   Seri adı, Goof'un kendi serilerinde (günlük, pazar hikâyesi, Goof soruyor) imza olarak sona taşındı.
2. Kalan her gönderiye hook_tipi yazar (HOOKLAR.md › Kanca tipleri); istatistikte "Kanca tipine göre" tablosu çıkar.
3. İki "Nasıl Yapılır?" gönderisini (#188, #261) zincire çevirir: ana gönderi kanca, adımlar ayrı parçalar,
   link yalnızca son parçada (thread'in kendi biçimi).
4. Yeni sabit gönderi #501 "Buradan başla" zinciri: saat çizelgesi yerine en çok okunan notlarımız. Linksiz
   (1 Aralık'ın linki #450'de; profil linki zaten var). Paylaşılınca profilde #500'ün yerine sabitlenir.

Kullanım: python3 plan/kanca_v1.py  (posts.json'u yerinde günceller; paylaşılmış gönderilere dokunmaz; tekrar
çalıştırmak aynı sonucu verir). Sonra: python3 bot.py --check
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from bot import LIMIT, fill, load, threads_len  # noqa: E402


def t(s):
    return s.strip('\n')


# ---------- 1. Yeni açılışlar (tam metin) ----------

REWRITE = {
    173: t('''
Work & Travel mülakatında işveren vardiyayı sorunca “Yes” yerine bunu de 💻

İşveren: The job is mostly night shifts. Is that okay?
Ece: That works for me. I'm flexible.
İşveren: Do you have any experience in food service?
Ece: Yes, I worked at a café in Kadıköy last summer.

📝 “That works for me.” = Bana uyar.
📝 “I'm flexible.” = Esneğim, saatler sorun değil.
📝 “food service” = yiyecek-içecek hizmeti.
'''),
    471: t('''
“TOEFL'dan kaç aldın?” sorusunun cevabı artık 1 ile 6 arasında bir sayı 📝

TOEFL iBT 21 Ocak 2026'dan beri 120 üzerinden değil; puanlar yarımşar puanlık bantlarla veriliyor ve CEFR (A1–C2) seviyeleriyle hizalı.

Geçiş döneminde, Ocak 2028'e kadar, belgede eski 0–120 karşılığı da yazıyor.

Reading ve Listening bölümleri de artık uyarlanabilir: ilk kısımdaki performansına göre ikinci kısım zorlaşıyor ya da kolaylaşıyor.

Sen hangi sınava hazırlanıyorsun: TOEFL, IELTS, YDS?
'''),
    472: t('''
YDS ya da YÖKDİL'e 2027'de gireceksen takvimi kaydet: ilk sınav 28 Şubat 📅

ÖSYM'nin 28 Ekim'de yayımladığı 2027 takvimine göre dil sınavları şöyle:

YÖKDİL/1: 28 Şubat 2027
YDS/1: 28 Mart 2027
YÖKDİL/2: 25 Temmuz 2027
YDS/2: 21 Kasım 2027

Yıl boyunca 12 e-YDS oturumu da var. Tarihler değişebilir; başvurmadan önce ÖSYM'nin sitesinden kontrol et.

Sen hangisine giriyorsun? Hedef puanın kaç?
'''),
    184: t('''
“I'm beat!” diyen arkadaşın kavgadan çıkmadı, sadece çok yorgun 😅

Hafta bitti, sen de bittin mi? O zaman bu akşamın cümlesi:

“I'm beat!”
= Çok yorgunum, bittim!

Burada “beat” fiil değil, sıfat: bitap, turşu gibi. Arkadaşlar arasında çok yaygın.

Biri “Going out tonight?” derse:
“Honestly? I'm beat. Maybe tomorrow!”
= Açıkçası bittim, belki yarın!

Sıra sende: “How was your week?” 👇
“My week was...” diye başla.
'''),
    189: t('''
Yabancı biriyle sohbet açmanın en kolay yolu iki kelime: “isn't it?” 🌉

Ortaköy'de, elimde kocaman bir kumpir, sahildeyim. Arkada cami ışıl ışıl, köprü renk renk.

Yanımdaki turiste döndüm:
“Beautiful night, isn't it?”
= Ne güzel bir gece, değil mi?

Sondaki “isn't it?” (tag question) küçük bir davet: Karşındaki onaylar, sohbet başlar. Turist “It really is!” dedi, on dakika sonra kumpirimi paylaşıyordum 😄

Sen olsan sohbeti nasıl sürdürürdün?

Goof'un günlüğü 💜
'''),
    473: t('''
Collins'in 2026 yılın kelimeleri listesinde iki sürpriz: biri futboldan, biri yapay zekâdan ⚽

Listede yalnızca “mogging” yoktu:

“hydration break”: 2026 Dünya Kupası'nda maçlara konan su molası. Taraftarlar bunun gizli reklam arası olduğunu söyleyip dalga geçti 😄

“P(doom)”: yapay zekânın insanlığın sonunu getirme ihtimaline dair tahmin. “What's your P(doom)?”

Bu yıl senin en çok duyduğun yeni kelime hangisiydi?
'''),
    192: t('''
İstanbul'da bir kedi kucağına kıvrılınca yan masaya ne dersin? 🐈

Cihangir'de bir kafenin önünde oturuyordum. Derken kocaman bir sarman gelip kucağıma kıvrıldı.

Mırlıyor, başını bana sürtüyor... Galiba beni mor bir yün yumağı sandı 😄

Yan masadakilere gururla söyledim:
“He's so friendly!”
= Ne kadar cana yakın!

Bir saat sonra arkasına bile bakmadan gitti. Kedi işte! Ama bütün pazarımı güzelleştirdi.

Goof'un pazar hikâyesi 💜
'''),
    474: t('''
İngilizce CV'ne “Turkey” mi yazıyorsun, “Türkiye” mi? Resmî bir cevabı var 🇹🇷

Birleşmiş Milletler, 2022'de ülkemizin İngilizce adını resmî olarak “Türkiye” olarak kaydetti. Yani İngilizce bir CV'de, e-postada, başvuru formunda “Türkiye” yazabilirsin; resmî ad bu.

Günlük İngilizcede birçok kişi hâlâ “Turkey” diyor; ikisini de duyarsın.

“I'm from Türkiye.” = Türkiyeliyim.

Sen yazarken hangisini kullanıyorsun?
'''),
    196: t('''
İnternetin en sevdiği soru: “What's your toxic trait?” 🎙️

= Kötü huyun ne? Şakayla sorulur, cevabı da şakayla verilir:

“My toxic trait is thinking I can finish a series in one night.”
= Kötü huyum, bir diziyi bir gecede bitirebileceğimi sanmak.

Sıra sende: “My toxic trait is…” diye başla, cevabını yorumlara İngilizce yaz 👇

Goof soruyor 💜
'''),
    197: t('''
“I agree” doğru ama ders kitabı gibi duruyor. Arkadaşlar arasında 2026'da böyle onaylanıyor 🙌

Arkadaşın bir şey söyledi, sen de katılıyorsun. Gündelik konuşmada şunları duyarsın:

“Facts!” = Kesinlikle, çok doğru!
“Fr.” = for real, cidden
“No cap.” = yalan yok, cidden

Haftanın sesli görevi: Bu hafta her gün bir şeye sesli “Facts!” de 😄 Sen en çok hangisini duyuyorsun?
'''),
    201: t('''
“This view is unreal!” diyen turist manzaranın sahte olduğunu söylemiyordu 😄

Uzungöl'deydim, sis dağlardan yavaş yavaş iniyordu. Yanımdaki turist telefonunu kaldırıp bağırdı: “This view is unreal!”

“unreal” burada “gerçek değil” demek değil: “inanılmaz, bu kadar güzel olamaz”.

Sonra ahşap bir evin önüne oturdum, elimde sıcak bir çay:
“It's so peaceful here.” = Burası çok huzurlu.

Senin “unreal” dediğin manzara neresi?

Goof'un günlüğü 💜
'''),
    475: t('''
Bir gün tişört, ertesi gün mont... İngilizcede bunun bir adı var 🌦️

“weather whiplash” = havanın bir uçtan öbür uca hızla geçmesi.

Cambridge Dictionary, 2026 yılın kelimesini açıklarken bunu izlenecek kelimeler arasında saydı.

“Sunny on Monday, snow on Tuesday. Talk about weather whiplash!”

Senin şehrinde bu hafta hava nasıl?
'''),
    208: t('''
Akışını dolduran üç şeyin İngilizce adı var. Biri yılın kelimesi seçildi 📱

1. “rage bait” = seni sinirlendirmek için yapılmış içerik. Oxford'un 2025 yılın kelimesi.
“Don't reply, it's just rage bait.”

2. “AI slop” = yapay zekâyla seri üretilmiş, özensiz içerik. “slop”, Merriam-Webster'ın 2025 kelimesiydi.
“My feed is full of AI slop.”

3. “doomscrolling” = kötü haberlerde durmadan kaydırmak.
“Stop doomscrolling and go to sleep!”

Senin akışında en çok hangisi var?
'''),
    476: t('''
Dictionary.com'un 2025 yılın kelimesi bir kelime bile değildi 🔢

Bir sayıydı: “67” (six seven).

Gen Alpha'nın okulda, oyunda, her yerde söylediği bir şaka; belli bir anlamı yok, olay da zaten bu 😄 Bu yılın (2026) seçimi ise “maxxing” oldu: bir şeyi sonuna kadar optimize etmek.

Sence bir sayı “kelime” sayılır mı?
'''),
    216: t('''
Masallarda ejderhaları öldüren kelime bugün en büyük iltifat ⚔️

“slay” aslında çok eski ve korkutucu bir kelime: “öldürmek”. Masallarda ejderhalar “slay” edilir.

Bugün Gen Z'de anlamı tamamen değişti: “harika yapmak, döktürmek”.
“You slayed that presentation!” = Sunumda döktürdün!

Bir kelime yüzyıllar içinde bu kadar değişebiliyor. Sen bu hafta neyi slay ettin?
'''),
    477: t('''
İngilizler “Saçmalık!” derken farkında olmadan Türkçe bir kelime kullanıyor 🤓

İngilizcede “Bosh!” “Saçmalık!” demek ve bu kelime Türkçedeki “boş”tan geliyor.

1830'larda bir İngiliz romanıyla yaygınlaştı: “That's all bosh!” = Hepsi boş laf!

Bugün daha çok İngiltere'de, biraz eski moda bir şakayla kullanılıyor. Sen Türkçeden İngilizceye geçmiş başka hangi kelimeyi biliyorsun?
'''),
    220: t('''
Efes'te gün batımında bir İngiliz turist tek cümle kurdu, hâlâ aklımda 🏛️

Mermer döşeli antik caddede yürüyordum, karşımda Celsus Kütüphanesi. Gün batımı, sütunlar, hafif bir rüzgâr...

Turist sessizce şunu söyledi:
“This is a core memory.”
= Bu an hiç unutulmayacak anılarımdan biri.

“core memory” = insanı insan yapan, unutulmaz anı. Bir animasyon filminden çıktı, şimdi herkesin dilinde.

Senin 2026'daki core memory'n hangisi?

Goof'un pazar hikâyesi 💜
'''),
    478: t('''
Yapay zekâya “bana şöyle bir uygulama yap” demenin İngilizce bir adı var 💻

Collins Sözlüğü'nün 2025 yılın kelimesi: “vibe coding”. Kodu satır satır yazmak yerine yapay zekâya ne istediğini anlatarak program yapmak.

“I built this app in a weekend. Pure vibe coding.”

“vibe” burada his, hava: “Kodu hissiyatla yazdım” gibi.

Sen yapay zekâya İngilizce mi yazıyorsun, Türkçe mi?
'''),
    224: t('''
“right now” her zaman “şu an” demek değil. Dizi sorusunda anlamı başka 📺

“What series are you watching right now?”
= Şu sıralar hangi diziyi izliyorsun?

Dizi sorulunca “right now” = bu aralar. Yani şu saniye ekranda ne var diye değil, hangi diziyi takip ettiğini soruyor 😄

Şöyle başlayabilirsin:
“I'm watching... It's about...”

Cevabını yorumlara İngilizce yaz, Goof'un cevabı ilk yorumda 💜
'''),
    479: t('''
Kameraya bakmıyormuş gibi poz vermenin 2026'da bir adı var: “aura farming” 😎

Cambridge Dictionary 2026'da sözlüğe ekledi: havalı, karizmatik görünmek için bilerek poz vermek, “aura” toplamak. Kelime 2025'te Oxford'un yılın kelimesi kısa listesindeydi.

“He's not even looking at the camera. Pure aura farming.”

Arkadaş grubunda en çok aura farming yapan kim? 😄
'''),
    236: t('''
“BRB” mesajda harika ama konuşurken genelde açık hâli söylenir. Üç kısaltma, üç örnek 📱

“BRB” = be right back (hemen dönüyorum)
“Pizza's here, BRB!”

“TBH” = to be honest (açıkçası)
“TBH, season one was better.”

“IDK” = I don't know (bilmiyorum)
“IDK what to watch tonight.”

Bunlar yazışma dili. Konuşurken: “I'll be right back.”
'''),
    480: t('''
Hiç tanışmadığın bir podcast'çiyi yakın arkadaşın gibi hissediyorsan bunun bir adı var 📺

Cambridge Dictionary'nin 2025 yılın kelimesi “parasocial”dı: hiç tanışmadığın biriyle (bir ünlüyle, yayıncıyla, hatta bir sohbet botuyla) kurduğun tek taraflı bağ.

“I have a parasocial relationship with my favourite podcaster.” = En sevdiğim podcast'çiyle tek taraflı bir bağım var.

Senin parasocial ilişkin kiminle? 😄
'''),
    240: t('''
“I'm down!” diyen arkadaşının morali bozuk değil, tam tersi 🍿

Hafta bitti, telefonuna kısacık bir mesaj geldi:
“Movie night?” = Film gecesi yapalım mı?

En rahat cevap:
👉 “I'm down!” = Varım!

Karıştırma: “I'm feeling down.” = Moralim bozuk 😅 Ama bir davete cevap olarak “I'm down!” neşeli bir “varım”.

Bu akşam film gecesi yapsan ne izlerdin? 🎬
'''),
    244: t('''
Altyazıda [sighs], [door creaks] gibi notlar görüyorsan İngilizce için hazine bulmuşsun 🎬

Bunlar SDH altyazısı (Subtitles for the Deaf and Hard of hearing), yani işitme engelliler için hazırlanan altyazı. Sesleri de yazar:
[laughs] = gülüyor
[whispers] = fısıldıyor
[phone buzzing] = telefon titriyor

Konuşmanın yanında seslerin kelimesini de öğrenirsin. Sen altyazıyı Türkçe mi açıyorsun, İngilizce mi?
'''),
    245: t('''
Diziyi altyazısız açtım. Yakaladığım tek şey “okay” ve “What?!” oldu 😅

Kendime çok güveniyordum 😎 İngilizce altyazıyı açınca bir de baktım ki hikâyenin çoğunu anlıyorum! Her kelimeyi değil ama:
“I got the gist.” = Ana fikri kaptım.
“gist” (cist) = bir şeyin özü

Dersim şu: İngilizce altyazıyla başla. Altyazısız izlemek hedef, başlangıç değil. Oraya birlikte varırız.

Goof'un günlüğü 💜
'''),
    481: t('''
Gen Z'de “yağ çekmek”in yeni adı bir donut'tan geliyor 🍩

“glazing”: donut'ın üstündeki şekerli kaplama (glaze) gibi, birini fazla övüp parlatmak.

“Stop glazing him, he's not that good.” = Yağ çekmeyi bırak, o kadar da iyi değil.

Övgü yerindeyse “glazing” değil, sadece “hyping someone up” 😄 Sen en son kime yağ çektin?
'''),
    248: t('''
Sokak müzisyenini videoya çekmeden önce sorman gereken tek cümle 🎸

Öğleden sonra İstiklal'deydim, elimde sıcacık kestane. Kalabalığın ortasında dünyayı gitarıyla gezen bir müzisyen çalıyordu.

Şarkı bitince alkışlayıp seslendim:
“That was amazing!” = Harikaydı!

Bir sonraki şarkıdan önce de sordum:
“Can I take a video?” = Video çekebilir miyim?

“Sure!” dedi ve kameraya göz kırptı 😄

Goof'un pazar hikâyesi 💜
'''),
    482: t('''
Plak, film kamerası, kâğıt ajanda: 2026'da hepsinin ortak bir adı var 📷

Cambridge'in 2026 yılın kelimesi kısa listesinde “analogue” da vardı: dijital teknoloji kullanmayan şey ya da etkinlik. Telefonsuz bir akşam da “analogue”.

“I'm getting into analogue hobbies: film photos and vinyl.”

Senin en sevdiğin dijital olmayan hobi ne?
'''),
    252: t('''
Erasmus'u istediğin şehirde yapabilseydin nereye giderdin? Cevabın için tek kalıp yeter ✈️

“If you could do Erasmus anywhere, where would you go?”
= Erasmus'u istediğin yerde yapabilseydin nereye giderdin?

Hayal sorusu, cevabı da hayal kalıbıyla: “I would go to… because…”
“I'd go to Lisbon because I love the sea.”

Cevabını yorumlara İngilizce yaz 👇

Goof soruyor 🎙️
'''),
    483: t('''
“Xmas”taki X aslında İngilizce bir harf değil 🎄

Yunanca bir harf: Χ (chi). “Hristos”un Yunanca yazılışı Χριστός'un ilk harfi.

Yani Xmas = Christmas. Okunuşu da çoğu zaman “Christmas”; “eks-mıs” diyen de var.

Yılbaşı tatilinde ne yapıyorsun?
'''),
    484: t('''
Yarın İngiltere'de “Boxing Day” ve boksla hiçbir ilgisi yok 🎁

Adının, eskiden Noel'in ertesi günü çalışanlara ve esnafa verilen hediye kutularından (Christmas box) geldiği söylenir. Bugün resmî tatil ve büyük indirim günü.

“Are you going to the Boxing Day sales?”

Sen indirim günlerinde neye bakarsın?
'''),
    272: t('''
ABD'de “I go to school in Boston” diyen biri lise öğrencisi olmayabilir 🎓

Orada üniversite öğrencisine çoğu zaman “Where do you go to school?” diye sorulur. “school” üniversiteyi de kapsıyor; “college” da günlük dilde üniversite demek.

İngiltere'de ise “uni”: “What are you studying at uni?”

Sen “üniversite” derken hangisini kullanırsın: university, college, uni?
'''),
    485: t('''
Vize almak için aylarca uğraştıysan bunun tek kelimelik İngilizcesi var 🎬

Dictionary.com'un 2026 yılın kelimesi kısa listesinde “odyssey” vardı. Sebeplerinden biri: yazın vizyona giren “The Odyssey” filmi.

“odyssey” = uzun, maceralı bir yolculuk. Kelime, Homeros'un Odysseus'un eve dönüşünü anlatan destanından geliyor.

“Getting my visa was a real odyssey.” = Vize almak tam bir destandı.

Senin 2026'daki “odyssey”in neydi?
'''),
    276: t('''
Hediye aldın, kasada “Paket yapar mısınız?” demen lazım. İngilizcesi tek cümle 🎁

Yılbaşına az kaldı. Pamukkale'de tanıştığım bir arkadaşıma hediye almak için Moda'daki küçük dükkânları gezdim. Sonunda mor bir atkıda karar kıldım. Başka renk mi olacaktı? 😄

Kasada dedim ki:
“It's a gift. Could you gift-wrap it?”
= Hediye olacak. Hediye paketi yapar mısınız?

Satıcı kurdeleyi bile mor seçti.

Goof'un pazar hikâyesi 💜
'''),
    280: t('''
Bu hafta herkes soracak: “What's your New Year's resolution?” Cevabın hazır mı? 🎯

= Yeni yıl hedefin ne?

“resolution” (re-zı-LUU-şın) burada kendine verdiğin söz, karar demek.

Şöyle başlayabilirsin:
“My New Year's resolution is to...”
ya da
“In 2027, I'm going to...”

Küçük ya da büyük, hedefini yorumlara İngilizce yaz 💜

Goof soruyor 🎙️
'''),
    285: t('''
Bu yıl Kapadokya'da balon oldum, Uzungöl'de sisle çay içtim. Hepsini tek cümleye sığdırdım 🌅

Gün batımında Galata Köprüsü'ndeydim: turuncu bir Haliç, olta sallayan balıkçılar, tepemde martılar.

Pamukkale'de çıplak ayakla yürüdüm, Efes'te sütunlar arasında dolaştım...

Galata'da “What a view!” demiştim. Şimdi sıra bunda:
“What a year!” = Ne yıl ama!

Yol arkadaşım olduğun için teşekkürler 🙏

Goof'un günlüğü 💜
'''),
    292: t('''
2026'yı tek İngilizce kelimeyle anlat. Benimki ilk yorumda 💜

“Describe 2026 in one word.”
= 2026'yı tek kelimeyle anlat.

Şöyle başlayabilirsin: “My word for 2026 is...”
Mesela: “Busy!”, “Crazy!”, “Unforgettable!”

Kelimeni yorumlara İngilizce yaz, nedenini de eklersen bayılırız.

Goof soruyor 🎙️
'''),
}


# ---------- 2. Zincirler ----------

CHAINS = {
    188: {
        'text': t('''
Evde konuşacak kimse yokken İngilizce konuşma pratiği nasıl yapılır? Tek başına, yüksek sesle 5 adım 🏠

Partner ya da kurs şart değil. Her adım kısa; asıl iş her gün tekrar etmek.

Kaydet, bu akşam 1. adımla başla 👇
'''),
        'chain': [
            t('''
1. Gününü 1 dakika boyunca İngilizce anlat.

Kronometreyi aç ve durma. Bilmediğin kelimede takılma, etrafından dolan: “the thing you use for...”

Takıldığın kelimeleri not al; yarın ilk iş onlara bak.
'''),
            t('''
2. Gördüğün üç eşyayı İngilizce tarif et.

Adını değil, ne işe yaradığını söyle:
“It's a thing you use to make coffee.”
= Kahve yapmak için kullandığın bir şey.

Kelime bilmediğinde konuşmayı sürdürmenin en iyi yolu bu.
'''),
            t('''
3. Shadowing: duyduğun bir cümleyi gölge gibi tekrar et.

Bir dizi sahnesinden ya da podcast'ten 5–10 saniyelik bir bölüm seç. Dinle, durdur, aynı tonla tekrar et. Üç kez.

Telaffuz, vurgu ve ritim birlikte gelişir.
'''),
            t('''
4. Kendine soru sor, sesli cevap ver.

“What did you do today?”
“What are you going to do this weekend?”

Cevap en az iki cümle olsun: biri ne yaptığın, biri nasıl hissettiğin.
“I went to the gym. I feel great!”
'''),
            t('''
5. Yarın aynı saatte tekrarla.

Alışkanlık bir ana bağlanınca kolaylaşır: kahveden sonra, otobüste, yatmadan önce...

Kısa olsun ama her gün olsun. Mükemmel olmasın, sesli olsun 💜
'''),
            t('''
Karşında cevap veren biri olsun istersen Goof hazır: LINGOOF'ta Goof'a dokun, “Ne yapalım?” diye sorunca “Konuş”u seç 🎙️

Bu zinciri kaydet 🔖 {LINK}
'''),
        ],
    },
    261: {
        'text': t('''
“Gramer biliyorum ama konuşamıyorum.” Neden olur, ne yapmalı? 💜

Neden: Gramer bilgisi okuyarak birikir, konuşma ise kullanarak gelişir. Bisiklete binmeyi kitaptan öğrenmedin, düşe kalka öğrendin 🚲

Ne yapmalı? 3 adım aşağıda 👇
'''),
        'chain': [
            t('''
1. Her gün kısa ama sesli konuş.

Kafanın içinde kurduğun cümle konuşma sayılmaz; ağzından çıkması gerekiyor. Ses, kas hafızası demek.

Başlamak için: gününü bir dakika boyunca yüksek sesle anlat.
'''),
            t('''
2. Önce konuş, sonra cilala.

Hata, konuştuğunun kanıtı. Cümleyi kafanda kusursuz kurmaya çalışırsan sıra sana hiç gelmez.

Yanlış söyledin mi? Düzelt, devam et:
“Sorry, I mean…” = Pardon, demek istediğim…
'''),
            t('''
3. Bildiğin kalıplarla başla, cümleyi uzatma.

Kısa ve doğru cümle, uzun ve donmuş cümleden iyidir:
“I'm not sure, but I think…”
“The thing is…”
“What I mean is…”

Bu üç kalıp bir sohbeti epey taşır.
'''),
            t('''
Bu akşamın görevi: Gününü bir dakika boyunca yüksek sesle İngilizce anlat.

Kalıpları sesli kullanmak için LINGOOF'ta Goof'a dokun, “Konuş”u seç; sen konuşursun, Goof sesli cevap verir 🎙️ {LINK}
'''),
        ],
    },
}


# ---------- 3. Yeni sabit gönderi ----------

NEW_POSTS = [{
    'n': 501, 'date': '2026-12-01', 'time': '15:30', 'series': 'Buradan Başla', 'topic': 'İngilizce',
    'hook_tipi': 'duygu',
    'text': t('''
Okulda yıllarca İngilizce gördün ama konuşurken donuyorsan doğru yerdesin 💜

Burada her gün gerçek hayattan bir sahne, işine yarayacak bir cümle ve hatanın Türkçe nedeni var. Yorumlara İngilizce yazarsan bakar, gerekirse nedenini söyleyerek düzeltiriz.

En çok okunan notlarımızla başla 👇
'''),
    'chain': [
        t('''
Kelime değil, kalıp topla 🧩

Kelime kelime konuşunca beynin önce Türkçe kurup sonra çeviriyor; yavaşlık buradan geliyor. Kalıpta tek parçayı değiştirmen yeter:

“Could I get...?” = ...alabilir miyim?
“Do you mind if I...?” = ...sam sorun olur mu?
“I'm not sure, but...” = Emin değilim ama...
'''),
        t('''
Otel resepsiyonu. Valizler elinde, sıra sende 🏨

“Hi, I have a reservation under the name Kaya.”
= Merhaba, Kaya adına bir rezervasyonum var.

“under the name” = ... adına. Görevli “What name is it under?” diye sorarsa kısa cevap: “It's under Kaya.” ✅
'''),
        t('''
Mülakatın ilk sorusu çoğu zaman “Tell me about yourself.” Ezber paragraf yerine 3 cümle:

Şimdi: “I'm a third-year tourism student.”
Geçmiş: “Last summer, I worked at a café.”
Gelecek: “This summer, I want to work in a busy team.”

Kendi bilgilerinle bir kez sesli söyle 🎙️
'''),
        t('''
Türkçe konuşurken araya İngilizce kelime giriyorsa bunun bir adı var: code-switching 🔀

İki dil konuşanlarda çok yaygın ve doğal bir durum.

İngilizce konuşurken Türkçe kelimeye kaçıyorsan da durma, cümleyi bitir. Sonra o kelimenin İngilizcesini not al.
'''),
        t('''
Bazı İngilizce kelimeler Türkçeden geçmiş 🤓

yoğurt → “yogurt”
köşk → “kiosk” (Fransızca üzerinden)
tülbent → “tulip” (lale): çiçek, tülbentten bir sarığa benzetilmiş 🌷

Yani İngilizceye sandığın kadar yabancı değilsin 😄
'''),
        t('''
Her gün yeni bir sahne, bir cümle ve hatanın Türkçe nedeni. Takip et, kaçırma 💜

Yorumlara İngilizce bir cümle yaz; hata varsa nedenini Türkçe söyleyerek düzeltelim. Hata yap. Düzelt. Devam et.

Goof'la sesli pratik için iPhone uygulamamızın linki profilde.
'''),
    ],
}]


# ---------- 4. Kanca tipleri (kalan her gönderi) ----------

HOOK = {
    'sahne': [170, 402, 172, 174, 403, 176, 405, 406, 190, 407, 408, 200, 204, 205, 206, 411, 209, 212, 214, 413, 414,
              220, 222, 226, 228, 417, 232, 234, 418, 238, 242, 421, 254, 423, 256, 424, 260, 262, 265, 266, 427, 273,
              274, 428, 429, 284, 288],
    'soru': [404, 181, 185, 453, 420, 431, 192, 474, 252, 280, 292],
    'hata': [177, 182, 410, 416, 237, 419, 422, 257, 460, 426, 430, 197, 224, 236],
    'merak': [452, 194, 198, 202, 213, 217, 218, 415, 456, 230, 269, 286, 425, 471, 184, 473, 196, 201, 475, 208, 476,
              216, 477, 478, 479, 480, 240, 244, 481, 482, 483, 484, 272, 485],
    'liste': [451, 180, 188, 193, 412, 455, 221, 457, 249, 258, 264, 277, 278, 462, 289, 433],
    'fayda': [450, 173, 178, 186, 454, 225, 458, 250, 253, 459, 461, 472, 189, 248, 276],
    'karşıt': [409, 281],
    'duygu': [210, 229, 233, 241, 246, 270, 282, 290, 293, 245, 285, 261],
    'diğer': [268],
}


def main():
    posts = load('posts.json')
    state = load('state.json')
    cfg = load('config.json', {})
    done = set(state['posted']) | {str(n) for n in state['skipped']}
    by_n = {p['n']: p for p in posts}
    hook_of = {n: tip for tip, ns in HOOK.items() for n in ns}
    dup = [n for tip, ns in HOOK.items() for n in ns if sum(n in v for v in HOOK.values()) > 1]
    if dup:
        sys.exit(f'Aynı gönderiye iki kanca tipi: {sorted(set(dup))}')

    changed = {'metin': 0, 'zincir': 0, 'tip': 0, 'yeni': 0}
    for n, text in REWRITE.items():
        p = by_n[n]
        if str(n) in done:
            continue
        if p['text'] != text:
            p['text'] = text
            changed['metin'] += 1
    for n, spec in CHAINS.items():
        p = by_n[n]
        if str(n) in done:
            continue
        if p['text'] != spec['text'] or p.get('chain') != spec['chain'] or 'reply' in p:
            p['text'], p['chain'] = spec['text'], spec['chain']
            p.pop('reply', None)
            changed['zincir'] += 1
    for new in NEW_POSTS:
        if new['n'] in by_n:
            if str(new['n']) not in done and by_n[new['n']] != new:
                by_n[new['n']].clear()
                by_n[new['n']].update(new)
                changed['yeni'] += 1
            continue
        posts.append(dict(new))
        by_n[new['n']] = posts[-1]
        changed['yeni'] += 1
    for p in posts:
        if str(p['n']) in done or p['date'] < '2026-12-01':
            continue
        tip = hook_of.get(p['n'])
        if tip and p.get('hook_tipi') != tip:
            p['hook_tipi'] = tip
            changed['tip'] += 1

    posts.sort(key=lambda p: (p['date'], p['time'], p['n']))
    missing = [p['n'] for p in posts if str(p['n']) not in done and p['date'] >= '2026-12-01' and not p.get('hook_tipi')]
    too_long = [(p['n'], threads_len(fill(x, cfg, p['n']))) for p in posts if str(p['n']) not in done
                for x in [p['text'], *(p.get('chain') or [])] if threads_len(fill(x, cfg, p['n'])) > LIMIT]
    (ROOT / 'posts.json').write_text(json.dumps(posts, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'Güncellendi: {changed["metin"]} açılış, {changed["zincir"]} zincir, {changed["yeni"]} yeni gönderi, '
          f'{changed["tip"]} kanca tipi.')
    if missing:
        print(f'hook_tipi eksik: {missing}')
    if too_long:
        print(f'Uzun metin: {too_long}')


if __name__ == '__main__':
    main()
