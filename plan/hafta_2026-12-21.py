#!/usr/bin/env python3
"""Pazar döngüsü önerisi: 21–27 Aralık haftası (20 Aralık 2026, öneri modu).

Veri (python3 haftalik.py, 20 Aralık 16:49; insights.json 20 Aralık 13:15; hafta = 12 Aralık 16:49 – 19 Aralık 16:49):
- Takipçi 77 (+2, önceki hafta +8). Hesap görüntülenmesi 7.115 (önceki 7.224); dönüşüm 1.000'de 0,28 (önceki 1,11).
  Gönderi başına medyan 12 (önceki 17). Başkalarından yorum iki haftadır 0 (önceki haftanın 0,14'ü #188 zincirinin
  kendi parçaları). Yanıtlarımız 67 yanıt / 5.829 görüntülenme / 17 beğeni (önceki hafta, 12 Aralık ölçümüyle,
  64 / 6.306 / 58). App Store tıklaması 9 (önceki 4): 5 profil linki, 3 sabit #500, 1 #451'in ilk yorumu.
- Kazananlar: #417 anket “Fair enough.” (72, sahne, 13:00) · #225 “Dizi izleyerek İngilizce konuşma pratiği nasıl
  yapılır?” (33, fayda, 21:00) · #415 anket “clock out” (28, sahne, 13:00). İki anket aynı kalıpta: tek cümlelik iş
  sahnesi + yerlinin, kelimesi kelimesine çevrilince yanıltan tek ifadesi + “Sence ne demek istiyor?” + cevap ilk
  yorumda. 13:00 son 14 günün en zayıf saati (medyan 7) iken haftanın medyanının 6 ve 2 katı.
- En çok görülen yanıt: “B1'den C1'e geçişte asıl fark kelime sayısı değil, düşünceni…” (1.006; karşıt açılış).
- En zayıflar: #414 (4, video, “Uygulamadan bir sahne.” açılışı) · #416 (4, video) · #216 (5, “slay”; ilk satırda
  İngilizce ifade yok, masal çerçevesi okurun hayatından uzak).
- Son 14 gün biçime göre medyan: anket 28 (3), zincir 18 (1), metin 16 (49), carousel 16 (7), video 5 (8). VİDEO KURALI
  çıktı (video ≤ 4; planda 4). Tüm zamanlarda 15 videonun hiçbiri 12'yi geçmedi; 17 anketin medyanı 27.
- Link: ilk yorumlardaki linkler bugüne dek 1 tıklama getirdi (#451), zincir sonu (#188) 0. Tıklamayı profil linki ve
  sabit gönderi getiriyor. Günde en fazla bir link kuralı aynı kaldı.
- 13 Aralık önerisi (pazar-dongusu-2026-12-13 dalı) ana plana alınmamış; bu betik ana planın bugünkü hâlinden çalışır.

Bu betik (yalnızca 21–27 Aralık; paylaşılmış ya da atlanmış gönderilere dokunmaz):
1. En zayıf 3 slotu kazananların üstüne yeniden kurar; numara, tarih, saat aynı:
   #422 (Pazartesi 13:00) Goof videosu → anket: “Ev arkadaşım” İngilizcede hangisi? (#421'in ilk yorumu “Yarın 13:00:
   Ev arkadaşı nasıl denir?” diye duyurdu; konu aynı kalır) · #483 (Çarşamba 11:00) “Xmas” bilgisi → en iyi
   yanıtımızdan “B1'den C1'e geçişte asıl fark kelime sayısı değil” (karşıt; seri “Yanıttan Gönderi”, ayrı ölçülsün
   diye) · #428 (Pazar 13:00) “Uygulamadan bir sahne” videosu → anket: İngiliz hocanın notu “Quite good.”
   Video 4'ten 2'ye iner (#424, #426); boşalan 13:00'ler son 14 günün en iyi serisine (Anket, medyan 28) gider.
   Video dosyaları medya dalında kalır.
2. 7 zayıf açılışı 10 kanca yöntemiyle yeniden yazar ve hook_tipi'ni günceller: #250, #253, #260, #264, #268, #273, #461.
3. #426'nın ilk yorumundaki “Pazar 13:00: uygulamadan bir sahne” duyurusunu yeni ankete göre düzeltir (link aynı).
4. Denetler: metin, ilk yorum ve zincir parçası ≤ 500 (bot.threads_len), değişen ilk satırlar ≤ 90 karakter, anket
   seçenekleri, ana metinde link yok, günde en fazla bir linkli gönderi, haftada 1–2 zincir, video ≤ 4, en az 4 kanca
   tipi ve tip başına en fazla 12, “adı var” açılışı en fazla 2.

Kanca seçimi (HOOKLAR.md, 10 kanca, 5 soru; kazanan / ikinci). Eşitlikte son 14 günün medyanı: fayda 20 > sahne 19 >
merak 15 > liste 14 > soru 9 = duygu 9 > hata 6; karşıt'ın verisi yok. Sahne haftada 12'ye ulaşınca eşitlik bir
sonraki tipe gitti.
- #422 sahne “Erasmus'ta yeni tanıştığın biri soruyor: Who do you live with?” / merak “Ev arkadaşının İngilizcesi
  İngiltere'de başka, ABD'de başka” (eskisi hata tipinde videoydu)
- #483 karşıt “B1'den C1'e geçişte asıl fark kelime sayısı değil” / merak “Aynı cümlenin B1 ve C1 hâli yan yana: fark
  kelimede değil” (eşitlikte karşıt: kazanan yanıtın kendi açılışı ve #12 “Kelime değil, kalıp topla” (645) ile aynı
  tip; karşıt'ın verisi yok, bu hafta ölçülsün)
- #428 sahne “Erasmus'ta ilk ödevin geri geldi. İngiliz hocanın notu iki kelime: Quite good.” / soru “Hocan ödevine
  Quite good yazdıysa sevinmeli misin?” (eskisi 103 karakterdi ve haftanın en zayıfı #414 ile aynı açılıştı)
- #250 fayda “Erasmus 2027–28'e başvuracaksan niyet mektubunun ilk cümlesi hazır” / merak “Erasmus niyet mektubunda
  seni öne çıkaran kısım because'tan sonra geliyor” (eskisi 113 karakterlik genel bir duyuruydu)
- #253 liste “Erasmus sözlüsünde Why do you want to go on Erasmus? sorusuna 3 parçalık cevap” / sahne “Erasmus
  sözlüsünde komisyon soruyor: So, why Erasmus? Bir dakikan var” (sahne sınırda; eskisi seri adıyla açılıyordu)
- #260 sahne “Londra'da bir fırındasın, vitrindekilerin hiçbirinin adını bilmiyorsun” / hata “Vitrinde uzaktakini
  gösterip these dersen başka tepsi gelebilir” (eskisi 107 karakterdi; içerik aynı)
- #264 merak “Bütünlemenin İngilizcesi İngiltere'de başka, ABD'de başka” / sahne “Erasmus'ta hoca duyurdu: The resit
  is in June.” (sahne sınırda; eskisi seri adıyla açılıyordu: “Kelime kutusu 📦 …3 okul kelimesi”)
- #268 liste “Bugün yabancı arkadaşına, ekibine ya da müşterine yazacaksan: 3 kutlama, 3 ton” / soru “Yabancı iş
  arkadaşlarına bugün Merry Christmas mı yazmalı, Happy holidays mı?” (eskisi özel gün duyurusuydu; yabancı özel
  günler tutmuyor: Thanksgiving 10, Black Friday 12, Halloween 7)
- #273 merak “Sofrada Buyrun, alın! demenin İngilizcesi kelimesi kelimesine Kendine yardım et!” / sahne “Erasmus'ta
  Turkish night: sarma, börek, baklava hazır ama kimse elini uzatmıyor” (sahne sınırda; Türkçe × İngilizce kesişimi
  MARKA.md'nin en çok okunan sütunu; eskisi 108 karakterdi)
- #461 fayda “Yılbaşında İngilizce mesaj atacaksan: grup, arkadaş, hoca ve iş için hazır 4 cümle” / hata “Hocana
  HNY!! 2027 is our year fr yazma” (eskisinde somut ifade, sayı ya da sahne yoktu)
Hafta sonunda tipler: sahne 12, merak 8, fayda 4, liste 4, hata 3, duygu 2, soru 1, karşıt 1.
Haftanın özet kartı (#277) değişmez: kartın 7 cümlesi (#250, #254, #256, #257, #258, #264, #273) yeni metinlerde duruyor.

Kaynaklar: Council of Europe, CEFR global ölçek (C1: “Can express him/herself fluently and spontaneously without much
obvious searching for expressions”; dili sosyal, akademik ve mesleki amaçlarla esnek kullanır); Oxford Learner's
Dictionaries, “quite” (İngiliz İngilizcesinde dereceli sıfatla “fairly”; örnek “Your essay is quite good”, vurguya göre
“very good” da olabilir; Kuzey Amerika'da genelde “very”); Oxford Learner's Dictionaries, “roommate” (Kuzey Amerika'da
ev paylaşılan kişi; İngiliz karşılığı flatmate); Dictionary.com, “homie” (argo: yakın arkadaş).

Kullanım: python3 plan/hafta_2026-12-21.py  (posts.json'u yerinde günceller; paylaşılmış ya da atlanmış gönderilere
dokunmaz; tekrar çalıştırmak aynı sonucu verir). Sonra: python3 bot.py --check
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from bot import LIMIT, fill, has_link, load, media_kind, poll_ok, threads_len  # noqa: E402
from kanca import TIPLER, ilk_satir  # noqa: E402

WEEK = ('2026-12-21', '2026-12-27')
FIRST_LINE_MAX = 90
TYPE_MAX = 12
TYPE_MIN = 4
VIDEO_MAX = 4
ADI_VAR = re.compile(r'\badı var\b', re.IGNORECASE)


def t(s):
    return s.strip('\n')


# ---------- 1. En zayıf 3 slot yeniden kuruluyor: numara, tarih, saat aynı ----------

REBUILD = {
    # Video → anket (#417/#415 kalıbı). #421'in ilk yorumu bu saati “Ev arkadaşı nasıl denir?” diye duyurdu.
    422: {
        'series': 'Anket', 'topic': 'Erasmus',
        'text': t('''
Erasmus'ta yeni tanıştığın biri soruyor: “Who do you live with?” 🏠

Cevabın “Ev arkadaşımla.” Peki İngilizcesi hangisi?
“I live with ___.”

Oyunu ver, açıklama ilk yorumda 👇
'''),
        'poll': ['my home friend', 'my flatmate', 'my house friend', 'my homie'],
        'reply': t('''
Cevap: my flatmate ✅

“I live with my flatmate.” = Ev arkadaşımla yaşıyorum.

İngiltere'de flatmate ya da housemate, ABD'de roommate. İngiltere'de “roommate” daha çok aynı odayı paylaştığın kişi.

“home friend” Türkçeden birebir çeviri; İngilizcede bu anlamı yok. “homie” ise argo, kanka demek 😄

Çarşamba 13:00: vize görüşmesinde ilk soru 💜
'''),
        'hook_tipi': 'sahne',
    },
    # En çok görülen yanıtımız (1.006) gönderiye: kendi açılışı, kendi sözlerimiz. Linksiz (çarşambanın linki #261'de).
    483: {
        'series': 'Yanıttan Gönderi', 'topic': 'İngilizce',
        'text': t('''
B1'den C1'e geçişte asıl fark kelime sayısı değil 🧩

Avrupa'nın seviye çerçevesi CEFR, C1'i şöyle anlatıyor: düşünceni pek kelime aramadan, akıcı ve kendiliğinden söylemek; dili okulda, işte, sosyal hayatta esnek kullanmak.

Aynı fikir, iki hâl:
“I don't agree. It's too expensive.”
“I see your point, but I'm not sure we can afford it.”

İkisi de doğru. İkincisi dinlediğini gösterir, itirazı yumuşatır. Esneklik bu.

Bildiğin bir cümleyi daha yumuşak yaz, yorumlarda birlikte bakalım 👇
'''),
        'reply': t('''
Bir örnek daha:
“It's difficult.” → “It's a bit tricky.”
= Biraz çetrefilli.

Anlam aynı, ton daha doğal. Hata yap. Düzelt. Devam et 💜
'''),
        'hook_tipi': 'karşıt',
    },
    # Video → anket. Eski açılış (“Uygulamadan bir sahne.”) haftanın en zayıfı #414 ile aynıydı.
    428: {
        'series': 'Anket', 'topic': 'Erasmus',
        'text': t('''
Erasmus'ta ilk ödevin geri geldi. İngiliz hocanın notu iki kelime: “Quite good.” 📝

Sence ne demek istiyor?

Oyunu ver, açıklama ilk yorumda 👇
'''),
        'poll': ['Harika olmuş', 'Fena değil', 'Hiç olmamış', 'Yeniden yaz'],
        'reply': t('''
Cevap: Fena değil ✅

İngiltere'de “quite” çoğu zaman cümleyi yumuşatır: “quite good” = iyi ama daha iyisi olabilir. Oxford'un sözlüğü örnek olarak tam bu cümleyi veriyor: “Your essay is quite good.” Vurguyla söylenirse “gayet iyi” de olabilir. ABD'de “quite” genelde “very” demek.

Neyi geliştirebileceğini sor:
“Could you tell me what I could improve?”
= Neyi geliştirebileceğimi söyler misiniz?

Yarın 13:00: mülakatın son sorusu 💜
'''),
        'hook_tipi': 'sahne',
    },
}


# ---------- 2. Zayıf açılışlar (10 kanca yöntemi; seçim gerekçeleri yukarıda) ----------

REWRITE = {
    250: ('fayda', t('''
Erasmus 2027–28'e başvuracaksan niyet mektubunun ilk cümlesi hazır ✍️

Niyet mektubu (motivation letter) şöyle açılabilir:
“I am applying for the Erasmus+ exchange programme because…”
= Erasmus+ değişim programına başvuruyorum, çünkü…

Fark “because”tan sonra başlıyor: genel bir cümle değil, sana özel bir sebep yaz. Bir ders, bir hoca, bir proje.

Bu hafta başvurudan ilk haftaya her gün bir Erasmus cümlesi ✈️ Sen hangi ülkeyi düşünüyorsun?
''')),
    253: ('liste', t('''
Erasmus sözlüsünde “Why do you want to go on Erasmus?” sorusuna 3 parçalık cevap 🎙️

Bir dakikalık cevap için:

Sebep: “I want to study in an international environment.”
Örnek: “My department doesn't offer courses in urban design.”
Hedef: “I want to work abroad after I graduate.”

Haftanın sesli görevi: Bu hafta her gün bu üç parçayı kendi bilgilerinle sesli söyle, telefona kaydet, dinle. İlk cümleni yorumlara yaz 👇
''')),
    260: ('sahne', t('''
Londra'da bir fırındasın, vitrindekilerin hiçbirinin adını bilmiyorsun 🥐

Parmağınla göstermen yeter:
“Could I get two of these?” = Bunlardan iki tane alabilir miyim?
“What's that one?” = Şu ne?

these = bunlar (yakında), those = şunlar (uzakta), that = şu (uzaktaki tek şey)

Gösterdiğin şey uzaktaysa: “Could I get two of those?”

Sen vitrinde ilk neyi gösterirdin? 😋
''')),
    264: ('merak', t('''
Bütünlemenin İngilizcesi İngiltere'de başka, ABD'de başka 📚

İngiltere'de “resit”, ABD'de “retake”:
“I have to resit the exam in June.” = Haziranda bütünlemeye gireceğim.

Erasmus'ta aynı dönemde duyacağın iki kelime daha:
“semester” = dönem (İngiltere'de çoğu zaman “term”)
“deadline” = son teslim tarihi: “The deadline is Friday at noon.”

Sen hiç bütünlemeye kaldın mı? 😅
''')),
    268: ('liste', t('''
Bugün yabancı arkadaşına, ekibine ya da müşterine yazacaksan: 3 kutlama, 3 ton 🎄

Kutladığını bildiğin arkadaşına:
“Merry Christmas!” = Mutlu Noeller! (KRİS-mıs, t okunmaz)

Bütün ekibe ya da emin değilsen:
“Happy holidays!” = İyi tatiller! Noel'i de yılbaşını da kapsar, herkese uyar.

Müşteriye ya da resmî bir karta:
“Season's greetings!” Kartlarda ve iş e-postalarında görülür.

Sen yabancı iş arkadaşlarına hangisini yazarsın?
''')),
    273: ('merak', t('''
Sofrada “Buyrun, alın!” demenin İngilizcesi kelimesi kelimesine “Kendine yardım et!” 🍽️

Erasmus'ta “Turkish night” yaptınız; masada sarma, börek, baklava. Misafirler bakıyor, kimse elini uzatmıyor:

👉 “Help yourself!” = Buyrun, alın, çekinmeyin!
👉 “Dig in!” = Hadi başlayın!

Biri tadınca soracak: “What's this called?” = Bunun adı ne?

Sen yabancı arkadaşlarına hangi Türk yemeğini tattırırdın?
''')),
    461: ('fayda', t('''
Yılbaşında İngilizce mesaj atacaksan: grup, arkadaş, hoca ve iş için hazır 4 cümle 🎆

Grup sohbeti: HNY!! 2027 is our year fr
Arkadaşa: Here's to more trips together!
Hocana: Thank you for all your support this year.
İş yerine: Wishing you a happy and healthy 2027!

Bu yıl kime İngilizce mesaj atacaksın?
''')),
}


# ---------- 3. İlk yorum düzeltmesi: #426 pazar 13:00'ü duyuruyordu ----------

REPLY_FIX = {
    426: t('''
Pazar 13:00: İngiliz hocanın iki kelimelik notu, övgü mü değil mi? Kaçırmamak için takip et 💜

LINGOOF: A1'den C1'e İngilizce, her şık için Türkçe açıklama, Goof'la sesli prova. İlk dersler ücretsiz 💜 {LINK}
'''),
}


def in_week(p):
    return WEEK[0] <= p['date'] <= WEEK[1]


def target(by_n, n):
    p = by_n.get(n)
    if p is None or not in_week(p):
        sys.exit(f'#{n} planda yok ya da {WEEK[0]}–{WEEK[1]} haftasında değil')
    return p


def main():
    posts = load('posts.json')
    state = load('state.json')
    cfg = load('config.json', {})
    done = set(state['posted']) | {str(n) for n in state['skipped']}
    by_n = {p['n']: p for p in posts}
    touched = set(REBUILD) | set(REWRITE) | set(REPLY_FIX)
    if len(touched) != len(REBUILD) + len(REWRITE) + len(REPLY_FIX):
        sys.exit('Aynı gönderi birden fazla bölümde')
    changed = {'slot': 0, 'açılış': 0, 'yorum': 0}
    skipped = []

    for n, spec in REBUILD.items():
        p = target(by_n, n)
        if str(n) in done:
            skipped.append(n)
            continue
        new = {'n': n, 'date': p['date'], 'time': p['time'], **spec}
        if p != new:
            p.clear()
            p.update(new)
            changed['slot'] += 1

    for n, (tip, text) in REWRITE.items():
        p = target(by_n, n)
        if str(n) in done:
            skipped.append(n)
            continue
        if p['text'] != text or p.get('hook_tipi') != tip:
            p['text'], p['hook_tipi'] = text, tip
            changed['açılış'] += 1

    for n, reply in REPLY_FIX.items():
        p = target(by_n, n)
        if str(n) in done:
            skipped.append(n)
            continue
        if p.get('reply') != reply:
            p['reply'] = reply
            changed['yorum'] += 1

    posts.sort(key=lambda p: (p['date'], p['time'], p['n']))
    (ROOT / 'posts.json').write_text(json.dumps(posts, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'Güncellendi: {changed["slot"]} slot yeniden kuruldu, {changed["açılış"]} açılış yeniden yazıldı, '
          f'{changed["yorum"]} ilk yorum düzeltildi.')
    if skipped:
        print(f'Paylaşılmış ya da atlanmış olduğu için dokunulmadı: {", ".join(f"#{n}" for n in sorted(skipped))}')

    # ---------- 4. Denetim ----------
    # Hafta düzeyindeki sayımlar (tip, zincir, video, link, kalıp) haftanın tüm planına bakar; böylece öneri hafta
    # ortasında uygulansa da aynı sonucu verir. Uzunluk denetimi yalnızca paylaşılmamış gönderilerde.
    week = [p for p in posts if in_week(p)]
    pending = [p for p in week if str(p['n']) not in done]
    problems = []
    for p in pending:
        for label, x in [('metin', p.get('text', '')), ('ilk yorum', p.get('reply') or ''),
                         *((f'zincir {i}', c) for i, c in enumerate(p.get('chain') or [], 1))]:
            n_len = threads_len(fill(x, cfg, p['n']))
            if n_len > LIMIT:
                problems.append(f'#{p["n"]} {label} {n_len} > {LIMIT}')
        if '{LINK}' in p.get('text', ''):
            problems.append(f'#{p["n"]}: link ana metinde')
        if p.get('poll') and not poll_ok(p['poll']):
            problems.append(f'#{p["n"]}: anket seçenekleri geçersiz')
        if p['n'] in touched and p['n'] not in REPLY_FIX:
            first = ilk_satir(p['text'])
            if len(first) > FIRST_LINE_MAX:
                problems.append(f'#{p["n"]}: ilk satır {len(first)} karakter > {FIRST_LINE_MAX}')
            if p.get('hook_tipi') not in TIPLER or p.get('hook_tipi') == 'etiket':
                problems.append(f'#{p["n"]}: hook_tipi geçersiz: {p.get("hook_tipi")}')
    links = {}
    for p in week:
        if has_link(p):
            links.setdefault(p['date'], []).append(p['n'])
    problems += [f'{d}: {len(ns)} linkli gönderi {ns}' for d, ns in sorted(links.items()) if len(ns) > 1]
    chains = [p['n'] for p in week if p.get('chain')]
    if not 1 <= len(chains) <= 2:
        problems.append(f'haftada {len(chains)} zincir (1–2 olmalı)')
    videos = [p['n'] for p in week if media_kind(p) == 'video']
    if len(videos) > VIDEO_MAX:
        problems.append(f'haftada {len(videos)} video > {VIDEO_MAX} (VİDEO KURALI)')
    types = {}
    for p in week:
        types[p.get('hook_tipi')] = types.get(p.get('hook_tipi'), 0) + 1
    if len(types) < TYPE_MIN:
        problems.append(f'haftada yalnızca {len(types)} kanca tipi')
    problems += [f'{k}: {v} gönderi > {TYPE_MAX}' for k, v in types.items() if v > TYPE_MAX]
    adi_var = [p['n'] for p in week if ADI_VAR.search(ilk_satir(p['text']))]
    if len(adi_var) > 2:
        problems.append(f'“adı var” açılışı {len(adi_var)} kez: {adi_var}')
    polls = [p['n'] for p in week if media_kind(p) == 'anket']

    print(f'Hafta {WEEK[0]} – {WEEK[1]}: {len(week)} gönderi ({len(pending)} paylaşılmamış) · zincir {chains} · '
          f'video {len(videos)} {videos} · anket {len(polls)} {polls} · linkli gün {len(links)}')
    print('Kanca tipleri: ' + ', '.join(f'{k} {v}' for k, v in sorted(types.items(), key=lambda kv: -kv[1])))
    print('Denetim: ' + ('sorun yok.' if not problems else f'{len(problems)} sorun'))
    for x in problems:
        print('  - ' + x)
    if problems:
        sys.exit(1)


if __name__ == '__main__':
    main()
