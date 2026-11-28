#!/usr/bin/env python3
"""Büyüme ve tıklama paketi (29 Kasım 2026): plana takipçi kazandıran gönderiler ekler.

Veri: en çok görülen ve en çok yorum alan seri "Bunu Biliyor muydun?" (ortalama 421 görüntülenme, gönderi başına 1,7
yorum; diğer serilerde 0–0,2). Yanıtlarımız son 7 günde 5.599 görüntülenme aldı, kendi gönderilerimiz 1.173: büyümenin
motoru sohbet. Bu yüzden:

- Pazartesi, çarşamba, cuma ve pazar 11:00'e 16 yeni "Bunu Biliyor muydun?" (30 Kasım – 27 Aralık). Hepsi doğrulanabilir
  dil bilgisi/köken bilgisi, uydurma istatistik yok; her biri kolay cevaplanan bir soruyla biter.
- İlk yorumu olmayan 13:00 video gönderilerine "Yarın 13:00" devam notu: ertesi günün konusu + takip daveti.
- "Buradan başla" tanıtım gönderisi (V3 kart, profile sabitlenecek): günlük düzen, Goof'un yorumlardaki düzeltmeleri,
  ilk yorumda takipli App Store linki.

Kullanım: python3 plan/buyume_v1.py  (posts.json'u yerinde günceller; paylaşılmış gönderilere dokunmaz; tekrar çalıştırılabilir)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
posts = json.loads((ROOT / 'posts.json').read_text(encoding='utf-8'))
state = json.loads((ROOT / 'state.json').read_text(encoding='utf-8'))
done = set(state['posted']) | {str(n) for n in state['skipped']}

SERI = "Her pazartesi, çarşamba, cuma ve pazar 11:00'de yeni bir “Bunu biliyor muydun?” geliyor. Kaçırmamak için takip et 💜"

FACTS = [
 ('2026-11-30', "Bunu biliyor muydun? 🤓\nİngilizcede “Bosh!” “Saçmalık!” demek ve bu kelime Türkçedeki “boş”tan geliyor.\n\n1830'larda bir İngiliz romanıyla yaygınlaştı: “That's all bosh!” = Hepsi boş laf!\n\nBugün daha çok İngiltere'de, biraz eski moda bir şakayla kullanılıyor. Sen Türkçeden İngilizceye geçmiş başka hangi kelimeyi biliyorsun?", SERI),
 ('2026-12-02', "Bunu biliyor muydun? 🦃\nİngilizcede hindiye “turkey” deniyor. Türkçede ise adı Hindistan'dan geliyor.\n\n1500'lerde Avrupa'ya Osmanlı toprakları üzerinden gelen beç tavuğuna “turkey cock” dendi. Amerika'dan gelen benzer kuşa da bu isim yapıştı. Biz de onu Hint diyarından geldi sanıp “hindi” dedik.\n\nYani iki dil birbirini işaret ediyor 😄 Sence hangi isim daha komik?", None),
 ('2026-12-04', "Bunu biliyor muydun? 👋\n“Goodbye” aslında dört kelimenin kısalmış hâli: “God be with ye” = Tanrı seninle olsun.\n\n1500'lerde yazıda kısaldı, sonra “good day” ve “good night”ın etkisiyle “God” “good”a döndü.\n\nTürkçedeki “Allaha ısmarladık”a ne kadar benziyor, değil mi? Sen vedalaşırken en çok ne dersin?", None),
 ('2026-12-06', "Bunu biliyor muydun? ☕\nDünyadaki dillerin çoğu çaya ya “te” ya da “çay” diyor. Belirleyen şey, çayın o ülkeye nasıl geldiği.\n\nDeniz yoluyla, Hollandalı tüccarların getirdiği yerlerde: tea, thé, Tee.\nKara yoluyla, İpek Yolu'ndan gelen yerlerde: çay, chai.\n\nİngilizce “tea” denizden, Türkçe “çay” karadan gelmiş. Sen günde kaç bardak içiyorsun? 😄", None),
 ('2026-12-07', "Bunu biliyor muydun? ✅\nDünyanın en çok kullanılan kelimelerinden “OK” bir gazete şakasından doğdu.\n\n1839'da Boston gazeteleri kelimeleri bilerek yanlış yazıp kısaltmakla eğleniyordu. “All correct” yerine “oll korrect” yazıp O.K. dediler. Şaka tuttu, kelime kaldı.\n\nBugün Türkçede de “okey” diyoruz. Sence Türkçe konuşurken en çok hangi İngilizce kelimeyi kullanıyoruz?", SERI),
 ('2026-12-09', "Bunu biliyor muydun? 🍦\nBu İngilizce kelimeler Türkçeden geçti:\n\nyogurt ← yoğurt\nkiosk ← köşk\nkismet ← kısmet\ncaviar ← havyar\nshish kebab ← şiş kebap\n\nKiosk İngilizcede artık gazete ya da bilet satılan küçük büfe demek. Başka bildiğin var mı? Yorumlara yaz, listeyi birlikte uzatalım.", None),
 ('2026-12-11', "Bunu biliyor muydun? 😵\nİngilizcede “ough” hep aynı yazılıyor ama en az 7 farklı okunuyor:\n\nthough (dou)\nthrough (thruu)\ntough (taf)\ncough (kof)\nbough (bau)\nthought (thoot)\nthorough (thara)\n\nYazıldığı gibi okunmayan bir dil öğrendiğimiz için yanlış telaffuz çok normal. Senin en çok takıldığın kelime hangisi?", None),
 ('2026-12-13', "Bunu biliyor muydun? 🔪\nknife, knee, know, knock... Bu kelimelerdeki k bir zamanlar okunuyordu.\n\nEski İngilizcede “knee” k'si de duyularak söylenirdi. 1600'lerden sonra k sesi düştü ama yazım değişmedi.\n\nYani İngilizce yazım, eski telaffuzun fotoğrafı gibi. Sen “knife”ı ilk gördüğünde nasıl okumuştun? 😄", SERI),
 ('2026-12-14', "Bunu biliyor muydun? 🙃\n“Nice” bugün “hoş, iyi” demek ama yüzyıllar önce “cahil, aptal” demekti.\n\nLatince “nescius” (bilmeyen) kelimesinden geldi. Zamanla anlamı “aşırı titiz”e, sonra “ince, hoş”a kaydı.\n\nKelimelerin de hayatı değişiyor yani. Sence Türkçede anlamı tamamen değişmiş bir kelime var mı?", None),
 ('2026-12-16', "Bunu biliyor muydun? 🏃\nOxford İngilizce Sözlüğü'nde tek başına “run” fiilinin 600'den fazla anlamı var.\n\nrun a company = şirket yönetmek\nrun out of time = vakti tükenmek\nmy nose is running = burnum akıyor\nthe show ran for years = gösteri yıllarca sürdü\n\nBu yüzden kelimeyi tek tek değil, kalıp içinde öğrenmek işe yarıyor. Sen “run”ı en çok hangi anlamda duyuyorsun?", None),
 ('2026-12-18', "Bunu biliyor muydun? ☎️\n“Hello” bugünkü yaygınlığını telefona borçlu.\n\nTelefon icat edildiğinde nasıl açılacağı tartışıldı. Graham Bell “Ahoy!” demeyi önerdi, Thomas Edison “Hello!”yu. Kazanan Edison oldu ve “hello” selamın kendisi hâline geldi.\n\nDüşünsene, bugün herkes telefonu “Ahoy!” diye açabilirdi 😄 Sen telefonu İngilizce nasıl açıyorsun?", None),
 ('2026-12-20', "Bunu biliyor muydun? 🔠\nİngilizcede her zaman büyük harfle yazılan tek zamir “I”.\n\nyou, he, she, we... hepsi cümle ortasında küçük. Ama “I” hep büyük. En yaygın açıklama: Orta Çağ'da tek başına duran küçük “i” yazıda kayboluyordu, okunsun diye büyütüldü.\n\nTürkçede “ben” için böyle bir kural yok. Mesaj yazarken sen de “i” mi yazıyorsun? 😄", SERI),
 ('2026-12-21', "Bunu biliyor muydun? 🐭\n“Muscle” (kas) Latincede “küçük fare” demek.\n\nLatince “musculus” = küçük fare. Romalılar kasılan bir kasın deri altında kıpırdayan bir fareye benzediğini düşünmüş.\n\nBir dahaki sporda aklına gelecek 😄 Sence hangi İngilizce kelimenin hikâyesi daha ilginçtir?", None),
 ('2026-12-23', "Bunu biliyor muydun? 🧴\n“Shampoo” aslında Hintçede “bastır, ov” demek.\n\n1700'lerde İngilizler Hindistan'daki masajı tanıdı; kelime önce masaj, sonra saç yıkama anlamına geçti.\n\npajamas, bungalow ve jungle da Hindistan'dan gelen kelimeler. Sen bunlardan hangisinin yabancı köklü olduğunu biliyordun?", None),
 ('2026-12-25', "Bunu biliyor muydun? ⌨️\n“The quick brown fox jumps over the lazy dog.” Bu cümlede İngilizcedeki 26 harfin hepsi var.\n\nKlavye ve yazı tipi denemelerinde bu yüzden kullanılıyor. Türkçede de var:\n“Pijamalı hasta yağız şoföre çabucak güvendi.” 29 harfin hepsi bu cümlede.\n\nSen de dene: tüm harfleri kullanan kısa bir İngilizce cümle kurabilir misin?", None),
 ('2026-12-27', "Bunu biliyor muydun? 🧍\n“Queue” (sıra, kuyruk) beş harf ama tek bir harf gibi okunuyor: “Q” (kyuu).\n\nİlk harften sonraki dört harf hiç ses vermiyor. İngiltere'de çok kullanılır: “Please join the queue.” = Lütfen sıraya girin. ABD'de daha çok “line” denir.\n\nSence İngilizcede okunuşu en şaşırtıcı kelime hangisi? 😄", SERI),
]

# 13:00 içeriklerinin kısa adları (ertesi günün devam notu için)
NEXT = {
 '2026-11-29': "“Kolay gelsin” İngilizcede nasıl denir?", '2026-11-30': "“I am agree” hatası",
 '2026-12-01': "bored mı, boring mi?", '2026-12-02': "uygulamadan bir sahne: in the evening",
 '2026-12-03': "vedalaşırken Türk usulü vs native", '2026-12-04': "restoranda hesap nasıl istenir?",
 '2026-12-05': "“I did a mistake” hatası", '2026-12-06': "“Geçmiş olsun” nasıl denir?",
 '2026-12-07': "“You alright?” selamına ne denir?", '2026-12-08': "tuzu kibarca istemek",
 '2026-12-09': "yaşını söylerken yapılan hata", '2026-12-10': "şaşırınca İngilizce ne denir?",
 '2026-12-11': "“Eline sağlık” nasıl denir?", '2026-12-12': "biri hapşırınca ne denir?",
 '2026-12-13': "uygulamadan bir sahne: drink mi, drinks mi?", '2026-12-14': "ışığı açmak: open mı, turn on mı?",
 '2026-12-15': "kafede doğal sipariş", '2026-12-16': "“Afiyet olsun” nasıl denir?",
 '2026-12-17': "“explain me” hatası", '2026-12-18': "toplantıda anlamadığını kibarca söylemek",
 '2026-12-19': "telefonda Türk usulü vs native", '2026-12-20': "“Kusura bakma” nasıl denir?",
 '2026-12-21': "“She work” hatası", '2026-12-22': "discuss about mu, discuss mu?",
 '2026-12-23': "sınavı geçen arkadaşa ne yazılır?", '2026-12-24': "“People is” hatası",
 '2026-12-25': "“Hayırlı olsun” nasıl denir?", '2026-12-26': "nezaket kalıpları: Türk usulü vs native",
 '2026-12-27': "uygulamadan bir sahne: wait for", '2026-12-28': "depends of mu, depends on mu?",
 '2026-12-29': "“Bakarım” İngilizcede nasıl denir?", '2026-12-30': "yılın 5 kalıbı tek yerde",
}

INTRO = {
 'n': 500, 'date': '2026-11-29', 'time': '00:43', 'series': 'Buradan Başla', 'topic': 'İngilizce',
 'img': 'v3/th-baslangic.jpg',
 'alt': "LINGOOF tanıtım kartı, Goof 2.0 ile: her gün 09:00 günün cümlesi, 11:00 bunu biliyor muydun ve kartlar, 13:00 Goof videosu, 18:00 soru ve mini test, 21:00 akşam notu.",
 'text': ("Buradan başla 💜\n\nLINGOOF'un Threads hesabına hoş geldin. Her gün Türkçe açıklamalı, kısa İngilizce:\n\n"
          "09:00 günün cümlesi\n11:00 bunu biliyor muydun? ve kartlar\n13:00 Goof videosu\n18:00 soru ve mini test\n21:00 akşam notu\n\n"
          "Yorumlara İngilizce yazarsan bakarız, hata varsa nedenini Türkçe söyleyerek düzeltiriz. Hata yap. Düzelt. Devam et."),
 'reply': "LINGOOF iPhone uygulaması: A1'den C1'e dersler, her şık için Türkçe açıklama, Goof'la sesli prova. İlk dersler ücretsiz 👉 {LINK}",
}


def main():
    have = {p['n'] for p in posts}
    added = 0
    if INTRO['n'] not in have:
        posts.append(dict(INTRO))
        added += 1
    for i, (d, text, reply) in enumerate(FACTS):
        n = 470 + i
        if n in have:
            continue
        p = {'n': n, 'date': d, 'time': '11:00', 'series': 'Bunu Biliyor muydun?', 'topic': 'İngilizce', 'text': text}
        if reply:
            p['reply'] = reply
        posts.append(p)
        added += 1
    teased = 0
    for p in posts:
        if str(p['n']) in done or p['time'] != '13:00' or p.get('reply') or p['date'] not in NEXT:
            continue
        topic = NEXT[p['date']]
        p['reply'] = f"Yarın 13:00: {topic}{'' if topic.endswith('?') else '.'} Her gün yeni bir Goof videosu; kaçırmamak için takip et 💜"
        teased += 1
    # aynı saatte iki gönderi olmasın
    slots = {}
    for p in posts:
        if str(p['n']) in done:
            continue
        key = (p['date'], p['time'])
        if key in slots:
            sys.exit(f'Çakışma: {key} → #{slots[key]} ve #{p["n"]}')
        slots[key] = p['n']
    posts.sort(key=lambda p: (p['date'], p['time'], p['n']))
    (ROOT / 'posts.json').write_text(json.dumps(posts, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'Eklenen: {added} gönderi · devam notu: {teased} video gönderisi')


if __name__ == '__main__':
    main()
