#!/usr/bin/env python3
"""7 Aralık kontrolü: video haftada en fazla 4, boşalan 13:00'lere en iyi gidenler (7 Aralık 2026).

Veri (insights.md ve haftalik.py, 7 Aralık 10:13):
- Son 14 günde biçime göre medyan görüntülenme: görsel 56, anket 40, metin 27, carousel 16, Goof videosu 6.
  Video ve carousel metnin altında; video 6 gönderide medyan 6 (en zayıf seri). 7 Aralık kontrolünün kuralı:
  video haftada en fazla 4, boşalan saatlere en iyi giden seri.
- En az 3 gönderisi olan seriler içinde en iyi giden “Bunu Biliyor muydun?” (medyan 37; haftanın en çok görülen
  gönderisi #472). Anket biçimi üç haftadır metnin üstünde (95/72, 40/30, 40/27).
- Kural: aynı gün zaten bir “Bunu biliyor muydun?” varsa boşalan saate anket konur, yoksa “Bunu biliyor muydun?”.

Bu betik:
1. Her hafta 3 videoyu (aynı 13:00 saatinde, aynı numarayla) yeni gönderiye çevirir:
   7–13 Aralık: #409 → Oxford 2026 “slopaganda”, #411 → Spotify Wrapped / “wrap up”, #413 → anket “rent-free”
   14–20 Aralık: #415 → anket “clock out”, #417 → anket “Fair enough.”, #418 → “horde” ← ordu
   21–27 Aralık: #423 → “kismet” ← kısmet, #425 → “brain rot” (1854, linkli), #427 → anket “gutted”
   Kalan videolar: 408, 410, 412, 414 · 416, 419, 420, 421 · 422, 424, 426, 428 · 429, 430, 431 ve #293 kapanış.
2. 28, 30 ve 31 Aralık'ın boş 11:00 saatlerine “Bunu biliyor muydun?” ekler (#486 Twixmas, #487 turquoise,
   #488 Auld Lang Syne): seri iyi gidiyor, kontrolün kuralı.
3. Kalan videoların ilk yorumundaki “Yarın 13:00: …” habercisini bir sonraki gerçek videoya göre düzeltir;
   “Her gün yeni bir Goof videosu” artık doğru olmadığı için çıkarılır.

Kanca seçimi (HOOKLAR.md, 10 kanca; kazanan / ikinci):
- #409 duygu “Akışındaki videonun gerçek mi yapay zekâ mı…” / merak “Oxford 2026'nın kelimesini seçti, internette…”
- #411 soru “Spotify Wrapped'ı paylaştın ama…” / merak “Spotify'ın yıl özetinin adındaki kelime…”
- #413 sahne “Yabancı arkadaşın yazdı: That song lives rent-free…” / duygu “Bir şarkı bütün gün aklından çıkmıyorsa…”
- #415 sahne “Work & Travel'da ilk vardiyan bitiyor…” / soru “clock out duyunca ne yaparsın?”
- #417 sahne “Neden geç kaldığını anlattın…” / hata “Fair enough'ı yeterince adil diye çevirirsen…”
- #418 merak “World of Warcraft'taki Horde ile Türkçedeki ordu…” / merak “Bir dilin adı bile ordu'dan geliyor: Urdu”
- #423 sahne “Erasmus'ta aynı kişiyle üç kez…” / merak “Kısmet 1800'lerde İngilizceye geçti…”
- #425 merak “Brain rot TikTok'tan çıkmış gibi duruyor…” / karşıt “Gen Z'nin kelimesi sanılan brain rot…”
- #427 sahne “Maç bitti. İngiliz arkadaşın tek satır yazdı…” / soru “I'm gutted iyi haber mi, kötü haber mi?”
- #486 merak “Yılbaşına kadar günlerin birbirine karıştığı bu haftanın…” / sahne “Ofis yarı boş…”
- #487 merak “turquoise kelimesinin içinde gizli bir Türk var” / sahne “Kaş'ta denize baktın…”
- #488 merak “Bu gece 00.00'da … şarkının adı İngilizce bile değil” / fayda “for old times' sake”
“bunun bir adı var” kalıbı 7–13 ve 21–27 Aralık'ta zaten iki kez kullanıldığı için o haftalarda kullanılmadı;
7–13 Aralık'ta merak zaten 12 olduğu için #409 ve #411'de ikinci en iyi kanca (duygu, soru) seçildi.

Kaynaklar: Oxford Languages 2026 duyurusu (1 Aralık; kısa liste doomerism, microdrama, post-literate),
Merriam-Webster 2025 “slop”, Spotify Wrapped 2026 (2 Aralık), Cambridge “that's a wrap”, etymonline “horde”
(1550'ler, Türkçe ordu, h- Lehçede), Merriam-Webster “kismet” (1800'ler, Türkçeden; Arapça qisma) ve
“turquoise” (Anglo-Fransızca turkeise “Türk”), Oxford 2024 “brain rot” (ilk kullanım 1854, Thoreau, Walden),
Cambridge Dictionary blog “Twixmas”, Britannica / Burns 1788 “Auld Lang Syne” (old long since).

Kullanım: python3 plan/kontrol_2026-12-07.py  (posts.json'u yerinde günceller; paylaşılmış ya da atlanmış
gönderilere dokunmaz; tekrar çalıştırmak aynı sonucu verir). Sonra: python3 bot.py --check
"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from bot import LIMIT, fill, load, threads_len  # noqa: E402

LINK_REPLY = ("Kaydırmak yerine biraz konuşmaya ne dersin? LINGOOF'ta Goof'la sesli prova yap, her şık için "
              "Türkçe açıklama al. A1'den C1'e, ilk dersler ücretsiz 💜 {LINK}")
FOLLOW = 'Kaçırmamak için takip et 💜'


def t(s):
    return s.strip('\n')


def fact(text, reply, hook):
    return {'series': 'Bunu Biliyor muydun?', 'topic': 'İngilizce', 'text': t(text), 'reply': t(reply), 'hook_tipi': hook}


def poll(text, options, reply, hook):
    return {'series': 'Anket', 'topic': 'İngilizce', 'text': t(text), 'poll': options, 'reply': t(reply),
            'hook_tipi': hook}


ANKET_SONU = 'Oyunu ver, açıklama ilk yorumda 👇'

# ---------- 1. Videonun yerine (aynı numara, tarih, saat) ----------

REPLACE = {
    409: fact('''
Akışındaki videonun gerçek mi yapay zekâ mı olduğunu anlayamıyorsan yalnız değilsin 🤖

Oxford 2026'nın kelimesini tam da bu konudan seçti:
“slopaganda” = slop + propaganda
Yapay zekâyla üretilip sosyal medyada hızla yayılan, düşük kaliteli propaganda.

“That video isn't news. It's slopaganda.”
= O video haber değil, slopaganda.

Finalde “doomerism”, “microdrama” ve “post-literate” da vardı.

Sen en son hangi videonun yapay zekâ olduğunu sonradan fark ettin?
''', '''
“slop”un kendisi de bir yılın kelimesiydi: Merriam-Webster 2025. Perşembe 18:00'de akışını dolduran üç kelimeyi daha anlatıyoruz 📱
''', 'duygu'),

    411: fact('''
Spotify Wrapped'ı paylaştın ama “wrapped” kelimesini toplantıda duysan anlar mıydın? 🎧

“wrap” = paketlemek (“gift-wrap” = hediye paketi yapmak)
“wrap up” = toparlayıp bitirmek

Sunumun sonunda: “To wrap up, ...” = Toparlarsak, ...
Toplantı uzayınca: “Let's wrap this up.” = Hadi toparlayalım.
Çekim bitince: “That's a wrap!” = Bu iş tamam!

Senin Wrapped'ında 1 numara kim çıktı?
''', '''
Bonus: Kışın İngiltere'de sık duyarsın: “Wrap up warm!” = Sıkı giyin! 🧣
''', 'soru'),

    413: poll(f'''
Yabancı arkadaşın yazdı: “That song lives rent-free in my head.” 🎶

Sence ne demek istiyor?

{ANKET_SONU}
''', ['Bedava dinliyorum', 'Aklımdan çıkmıyor', 'Şarkıdan sıkıldım', 'Ezbere biliyorum'], '''
Cevap: Aklımdan çıkmıyor ✅

“lives rent-free in my head” = kafamda kira ödemeden yaşıyor, yani bir türlü çıkmıyor. Şarkı, bir sahne ya da birinin bir sözü için kullanılır:

“That meme lives rent-free in my head.” 😄

Arkadaş arası bir ifade. Senin kafanda bu ara kira ödemeden ne yaşıyor?
''', 'sahne'),

    415: poll(f'''
Work & Travel'da ilk vardiyan bitiyor. Müdürün: “You can clock out now.” ⏰

Sence ne diyor?

{ANKET_SONU}
''', ['Çıkış yapabilirsin', 'Saati ayarlayabilirsin', 'Mola verebilirsin', 'Kasayı kapatabilirsin'], '''
Cevap: Çıkış yapabilirsin ✅

“clock in” = işe giriş kaydı yapmak
“clock out” = mesaiyi bitirip çıkış kaydı yapmak

Adı, eskiden kart basılan iş saatinden (time clock) geliyor. Bugün birçok yerde uygulamadan yapılıyor.

“Don't forget to clock out!” = Çıkış yapmayı unutma!

Saatlik işlerde bu kayıt önemli ⏰
''', 'sahne'),

    417: poll(f'''
Neden geç kaldığını anlattın. İngiliz ekip arkadaşın tek cümle kurdu: “Fair enough.” 🤝

Sence ne demek istiyor?

{ANKET_SONU}
''', ['Mantıklı, tamam', 'Bu hiç adil değil', 'Yeterince bekledim', 'Bir daha olmasın'], '''
Cevap: Mantıklı, tamam ✅

“Fair enough.” = Anlaşılır, haklısın. Karşındakinin açıklamasını kabul ettiğini söyler; kelimesi kelimesine “yeterince adil” diye çevirirsen anlam kaçar.

“The traffic was terrible.” – “Fair enough.” 🤝

Tonu nötr: bazen “ikna oldum”, bazen “peki, öyle olsun”. İngiltere'de sık duyarsın.
''', 'sahne'),

    418: fact('''
World of Warcraft'taki “Horde” ile Türkçedeki “ordu” aynı kökten geliyor ⚔️

İngilizcedeki “horde” 1550'lerde Türk dillerindeki “ordu”dan, Avrupa dilleri üzerinden geçti. Baştaki “h” muhtemelen Lehçede eklendi.

Bugün “horde” büyük, çoğu zaman taşkın bir kalabalık demek:
“A horde of tourists filled the street.” = Sokağa turist akını oldu.

Pakistan'ın ulusal dili Urdu'nun adı da aynı kökten: “ordu dili”.

WoW oynadıysan: Horde mu, Alliance mı? 🎮
''', '''
Karıştırma: “hoard” = istiflemek, biriktirmek. “He hoards snacks.” = Atıştırmalık istifliyor 😄 Çoğu aksanda ikisi aynı okunur, fark yazımda.
''', 'merak'),

    423: fact('''
Erasmus'ta aynı kişiyle üç kez aynı kafede karşılaştın. Gülümsedi: “It's kismet!” 💘

Evet, bizim “kısmet”. İngilizceye 1800'lerde Türkçeden geçti; kökü Arapça “qisma” (pay, nasip).

İngilizcede “kader” demek. Merriam-Webster'a göre çoğunlukla mutlu tesadüfler, özellikle aşk hikâyeleri için kullanılıyor.

“Meeting you here again? It must be kismet!”
= Seninle yine burada karşılaşmak mı? Kısmetmiş!

Senin “kismet” dediğin bir anın var mı?
''', '''
Okunuşu: KİZ-met (s, z gibi okunur) 🎧 Ama “Kısmetse görüşürüz” derken “kismet” kullanılmaz: “Hopefully we'll meet again.” daha doğal.
''', 'sahne'),

    425: fact('''
“Brain rot” TikTok'tan çıkmış gibi duruyor ama ilk kez 1854'te bir kitapta geçti 📚

“brain rot” = beyin çürümesi. Sıradan, düşük kaliteli içeriği durmadan tüketince zihnin körelmesi.

Oxford 2024'te yılın kelimesi seçti ve ilk kullanımı buldu: Thoreau'nun “Walden” kitabı. Thoreau, patates çürüklüğüne çare arayan İngiltere'ye beyin çürüklüğünü soruyordu.

“Three hours of reels? That's pure brain rot.”
= Üç saat reels mi? Resmen beyin çürümesi.

Senin kaydırma saatin kaçta başlıyor? 😅
''', LINK_REPLY, 'merak'),

    427: poll(f'''
Maç bitti. İngiliz arkadaşın tek satır yazdı: “I'm absolutely gutted.” ⚽

Sence nasıl hissediyor?

{ANKET_SONU}
''', ['Çok mutlu', 'Yıkılmış', 'Çok aç', 'Çok yorgun'], '''
Cevap: Yıkılmış ✅

“gutted” İngiltere'de “çok üzgün, hayal kırıklığına uğramış” demek. Maç kaybedilince, bilet tükenince, plan iptal olunca:

“I'm gutted I missed the concert.” = Konseri kaçırdığım için yıkıldım.

Kelimesi kelimesine “içi boşaltılmış”, his tam bu 😅 Sen en son neye “gutted” oldun?
''', 'sahne'),
}

# ---------- 2. 28–31 Aralık'ın boş 11:00 saatleri ----------

NEW_POSTS = [
    {'n': 486, 'date': '2026-12-28', 'time': '11:00', **fact('''
Yılbaşına kadar günlerin birbirine karıştığı bu haftanın İngilizcede bir adı var 🗓️

“Twixmas” = Noel ile yılbaşı arasındaki günler.
Eski bir kelime olan “betwixt” (arasında) + Christmas.

Daha çok İngiltere'de kullanılan, gayriresmî bir kelime. İşler yavaşlar, kimse günlerden ne olduğunu bilmez:

“What day is it? No idea, it's Twixmas.”
= Bugün günlerden ne? Hiç bilmiyorum, Twixmas işte.

Sen bu hafta çalışıyor musun, tatilde misin?
''', '''
Aynı günlere “Twixtmas” ya da “Betwixtmas” diyenler de var 😄 Hepsi arkadaş arası; iş e-postasında “between Christmas and New Year” yaz.
''', 'merak')},
    {'n': 487, 'date': '2026-12-30', 'time': '11:00', **fact('''
“turquoise” kelimesinin içinde gizli bir Türk var 💎

Fransızcada “pierre turquoise” = Türk taşı. Taşın Avrupa'ya Türk topraklarından geçerek geldiği düşünülüyor; rengin adı da taştan geliyor.

Okunuşu: TÖR-koyz ya da TÖR-kwoyz.

“The sea in Kaş is so turquoise!”
= Kaş'ta deniz öyle turkuaz ki!

Sence İngilizcede en güzel renk adı hangisi?
''', '''
Adında Türk geçen iki ifade daha: “Turkish delight” = lokum, “Turkish coffee” = Türk kahvesi ☕ Yabancı arkadaşına ikram ederken: “Would you like some Turkish delight?”
''', 'merak')},
    {'n': 488, 'date': '2026-12-31', 'time': '11:00', **fact('''
Bu gece 00.00'da İngilizce konuşulan ülkelerde söylenen şarkının adı İngilizce bile değil 🎶

“Auld Lang Syne” İskoç dilinde (Scots). Robert Burns 1788'de eski bir halk şarkısından yazdı. Kelimesi kelimesine “old long since”, yani “çok eskiden”.

Anlamı: eski günlerin hatırına. Bugünkü İngilizcede de var:

“Let's meet up for old times' sake.”
= Eski günlerin hatırına buluşalım.

Bu yıl “for old times' sake” kime yazacaksın? 💜
''', '''
Okunuş ipucu: “syne” = “sign” gibi okunur, “zayn” değil 🎶
''', 'merak')},
]

# ---------- 3. Kalan videoların habercisi (bir sonraki gerçek video) ----------

TEASER = {
    408: 'Çarşamba 13:00: “Ses atarım” nasıl denir?',
    410: 'Cuma 13:00: “Bittim” nasıl denir?',
    412: 'Pazar 13:00: uygulamadan bir sahne.',
    414: 'Salı 13:00: “Laf sokmak” nasıl denir?',
    416: "Cuma 13:00: “Cuma'ya kadar”: until mi, by mı?",
    419: 'Yarın 13:00: “Gaza getirmek” nasıl denir?',
    420: "Yarın 13:00: İngiltere'de “Cheers!”.",
    421: 'Yarın 13:00: “Ev arkadaşı” nasıl denir?',
    422: 'Çarşamba 13:00: vize görüşmesinde ilk soru.',
    424: 'Cuma 13:00: “Kıyamam” nasıl denir?',
    426: 'Pazar 13:00: uygulamadan bir sahne.',
    428: 'Yarın 13:00: mülakatın son sorusu.',
    429: 'Yarın 13:00: “Darısı başına” nasıl denir?',
    430: 'Yarın 13:00: “Oh olsun” nasıl denir?',
    431: "Yarın 13:00: Aralık'ın 5 altın cümlesi tek yerde.",
}
OLD_TAIL = 'Her gün yeni bir Goof videosu; kaçırmamak için takip et 💜'


def new_teaser(reply, head):
    """İlk paragrafı (habercisi) değiştirir; varsa link paragrafını korur."""
    parts = (reply or '').split('\n\n', 1)
    rest = parts[1] if len(parts) > 1 else ''
    first = f'{head} {FOLLOW}'
    return f'{first}\n\n{rest}' if rest else first


def week_of(d):
    x = date.fromisoformat(d)
    return (x - timedelta(days=x.weekday())).isoformat()


def main():
    posts = load('posts.json')
    state = load('state.json')
    cfg = load('config.json', {})
    done = set(state['posted']) | {str(n) for n in state['skipped']}
    by_n = {p['n']: p for p in posts}
    changed = {'video': 0, 'yeni': 0, 'haberci': 0}

    for n, spec in REPLACE.items():
        p = by_n[n]
        if str(n) in done:
            continue
        new = {'n': n, 'date': p['date'], 'time': p['time'], **spec}
        if p != new:
            p.clear()
            p.update(new)
            changed['video'] += 1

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

    for n, head in TEASER.items():
        p = by_n[n]
        if str(n) in done or not p.get('video'):
            continue
        reply = new_teaser(p.get('reply'), head)
        if p.get('reply') != reply:
            p['reply'] = reply
            changed['haberci'] += 1

    posts.sort(key=lambda p: (p['date'], p['time'], p['n']))
    (ROOT / 'posts.json').write_text(json.dumps(posts, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'Güncellendi: {changed["video"]} video yeni gönderiye çevrildi, {changed["yeni"]} yeni gönderi, '
          f'{changed["haberci"]} video habercisi.')

    # denetim özeti: hafta başına video, kalan eski haberci, uzunluk
    vids = {}
    for p in posts:
        if str(p['n']) in done or p['date'] < '2026-12-07':
            continue
        if p.get('video'):
            vids.setdefault(week_of(p['date']), []).append(p['n'])
        if OLD_TAIL in (p.get('reply') or ''):
            print(f'Eski haberci kaldı: #{p["n"]}')
        for x in [p.get('text', ''), p.get('reply') or '', *(p.get('chain') or [])]:
            if threads_len(fill(x, cfg, p['n'])) > LIMIT:
                print(f'Uzun: #{p["n"]} {threads_len(fill(x, cfg, p["n"]))}')
    for w, ns in sorted(vids.items()):
        print(f'Hafta {w}: {len(ns)} video {ns}')


if __name__ == '__main__':
    main()
