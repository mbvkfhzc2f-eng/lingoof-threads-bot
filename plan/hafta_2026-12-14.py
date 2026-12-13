#!/usr/bin/env python3
"""Pazar döngüsü önerisi: 14–20 Aralık haftası (13 Aralık 2026, öneri modu).

Veri (python3 haftalik.py, 13 Aralık 16:48; insights.json 12 Aralık 22:52; hafta = 5 Aralık 16:48 – 12 Aralık 16:48):
- Takipçi 75 (+8, önceki hafta +5). Hesap görüntülenmesi 6.787 (önceki 8.987); dönüşüm 1.000'de 1,18 (önceki 0,56).
  Gönderi başına medyan 11 (önceki 16). Yanıtlarımız 64 yanıt / 6.306 görüntülenme (önceki hafta 6 Aralık ölçümüyle
  54 / 7.879). App Store tıklaması 4 (önceki 9); bu haftanın 4'ü de profil linkinden (th-bio 8 → 12).
- Kazananlar hep metin: #209 “the ick” (453, sahne, 21:00; 1 repost, 1 alıntı), #475 “weather whiplash” (65, merak),
  #202 “spill the tea” (60, merak, eskisi → yenisi). En çok görülen yanıt YDS'ye çalışan birine yazıldı (1.676; ikincisi
  de YDS, 455): somut tarih (28 Mart) + ilk adım (çıkmış bir YDS'yi süre tutarak çözmek).
- En zayıflar: #197 (1, hata), #192 (3, soru), #474 (3, soru). 7 Aralık hesabın en düşük günüydü (227 görüntülenme);
  o gün çıkan 5 gönderinin hiçbiri 8'i geçmedi.
- Son 14 gün biçime göre medyan: metin 21, zincir 16 (1 gönderi), carousel 12, video 6. Aynı 11:00 saatinde metin
  “Bunu biliyor muydun?” medyanı 37 (7 gönderi), Goof Kartları carousel'ı 13 (6 gönderi). En zayıf seriler: Goof Videosu
  (6), Goof Kartları (13), Güncel İngilizce (18).
- Video kuralı çıkmadı (VİDEO KURALI yazmadı): video medyanı 6 < metin 21 ama ortalama beğeni 0,6 > 0,4. Gelecek hafta
  zaten 4 video var (#416, #419, #420, #421); dokunulmadı.
- Zincir #188: 16 görüntülenme. İstatistikteki 5 “yorum” botun kendi zincir parçaları: Threads ana gönderinin yanıt
  sayısına tüm alt yanıtları katıyor (6 parça − botun ilk parçası = 5, ilk ölçümden beri sabit). Gerçek yorum yok;
  zincir şimdilik kanıtlanmadı, bu yüzden haftada 1 zincir (alt sınır).
- Link: ilk yorumdaki ve zincir sonundaki linkler bugüne dek 0 tıklama (#500'ün görseli 1). Linksiz gün sorun değil.
- Haftada üç açılış “… bir adı var” kalıbındaydı (#478, #479, #480); HOOKLAR.md › Yapma: aynı kalıp en fazla 2.

Bu betik (yalnızca 14–20 Aralık, paylaşılmamış ve atlanmamış gönderiler):
1. En zayıf 3 slotu (11:00 Goof Kartları carousel'ları) kazananların üstüne yeniden kurar; numara, tarih, saat aynı:
   #456 (Salı) en iyi yanıtımızdan YDS gönderisi (metin, linksiz) · #457 (Perşembe) #209'un kalıbı: kısa ilişki
   sahnesi + Gen Z kelimesi + herkesin cevabı olan soru (“situationship”) · #458 (Cumartesi) Erasmus sözlüsü zinciri:
   carousel'ın 5 sorusu parça parça, link yalnızca son parçada (haftanın tek zinciri, günün tek linki).
2. 8 zayıf açılışı 10 kanca yöntemiyle yeniden yazar ve hook_tipi'ni günceller: #224, #225, #228, #230, #232, #237,
   #479, #249 (seri adıyla açılan, 90 karakteri aşan, soyut ya da “adı var” kalıbını üçüncü kez kullanan ilk satırlar).
3. Denetler: metin/yorum/zincir parçası ≤ 500 (bot.threads_len), değişen ilk satırlar ≤ 90 karakter, günde en fazla bir
   linkli gönderi, haftada 1–2 zincir, en az 4 kanca tipi ve tip başına en fazla 12, “adı var” açılışı en fazla 2.

Kanca seçimi (HOOKLAR.md, 10 kanca, 5 soru; kazanan / ikinci). Eşitlikte son 14 günün medyanı: soru 18 = fayda 18 >
merak 15 > liste 14 > sahne 11 > hata 6 = duygu 6 (fayda ile soru eşitse ortalama: fayda 30 > soru 18).
- #224 sahne “Yabancı arkadaşın yazdı: What are you watching right now?…” / hata (eski) “right now her zaman şu an
  demek değil” (hata son 14 günde medyan 6, Goof Soruyor tüm zamanlarda medyan 9)
- #225 fayda “Dizi izlerken konuşma pratiği yapmanın en kolay yolu: duraklat tuşu” / sahne “Dizide bir replik çok
  hoşuna gitti. Geri sar, bir kez de sen söyle” (eskisi seri adıyla açılıyordu)
- #228 soru “Don't spoiler me! doğru bir cümle mi?” / sahne “Yabancı arkadaşların grupta finali konuşuyor…” (eskisi
  125 karakterdi)
- #230 soru “Bir şey söyledin, arkadaşın No way! dedi. Şaşırdı mı, reddetti mi?” / hata “No way!'ı hep olmaz diye
  anlıyorsan yarısını kaçırıyorsun” (eskisi “İki kelime, iki zıt anlam”: İngilizce ifade de sahne de yoktu)
- #232 sahne “Erasmus arkadaşınla görüntülü konuşuyorsun, tam en heyecanlı yerde görüntü donuyor” / hata “Görüntülü
  aramada You're breaking up duyunca ayrılık sanma” (eskisi 150 karakterdi)
- #237 soru “Mülakatta I'm lowkey nervous dersen ne olur?” / sahne “Yarın mülakatın var, arkadaşına lowkey nervous
  yazdın. Peki işverene?” (eskisi “Bugünkü argo…” bağlamsız ve soyuttu)
- #479 merak “Fotoğrafta kameraya bakmıyormuş gibi poz veren arkadaşın aslında farming yapıyor” / hata “farming
  sadece tarım değil” (eskisi haftanın üçüncü “adı var” açılışıydı ve cevabı ilk satırda veriyordu)
- #249 fayda “Dizi izlerken duyacağın 7 ifadeyi tek karta topladık, kaydet” / liste “Bu hafta dizi ve internetten
  7 ifade: kaçı kulağına çarpacak?” (eskisi “Haftanın özeti:” seri adıyla açılıyordu; kart aynı 7 ifade)
- #456 fayda “28 Mart'ta YDS'ye gireceksen bu hafta bir sabahını ayır: 80 soru, 180 dakika” / karşıt “YDS'ye kelime
  listesiyle değil, çıkmış bir sınavla başla” (karşıt'ın son 14 günde verisi yok)
- #457 merak “Sevgili değil, arkadaş da değil. Bu hâl Oxford'un yılın kelimesi finaline kadar çıktı” / sahne “Altı
  aydır görüşüyorsunuz ama Neyiz biz? sorusunun cevabı hâlâ yok” (soru seçeneği “İngilizcede ne denir?” #416 ve #420'deki
  “nasıl denir” kalıbını üçe çıkaracağı için elendi; “delulu” #455'te işlendiği için seçilmedi)
- #458 fayda “Erasmus başvurusu yaklaşıyorsa sözlü için bu 5 soruyu şimdiden sesli prova et” / soru “Erasmus
  sözlüsünde Why this university? diye sorulsa ilk cümlen hazır mı?”
Hafta sonunda tipler: sahne 10, merak 8, fayda 5, duygu 5, soru 4, hata 3.

Kaynaklar: ÖSYM 2027 sınav takvimi (YDS/1 28 Mart 2027, YDS/2 21 Kasım 2027); YDS 80 soru, 180 dakika, yanlış doğruyu
götürmez, her doğru 1,25 puan (ÖSYM kılavuzu, haberler); ÖSYM her YDS oturumunun temel soru kitapçığını ve cevap
anahtarını sitesinde yayımlıyor; Oxford Word of the Year 2023 (OUP, 4 Aralık 2023: finalistler rizz, Swiftie, prompt,
situationship; kazanan rizz).

Kullanım: python3 plan/hafta_2026-12-14.py  (posts.json'u yerinde günceller; paylaşılmış ya da atlanmış gönderilere
dokunmaz; tekrar çalıştırmak aynı sonucu verir). Sonra: python3 bot.py --check
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from bot import LIMIT, fill, has_link, load, media_kind, threads_len  # noqa: E402
from kanca import ilk_satir  # noqa: E402

WEEK = ('2026-12-14', '2026-12-20')
FIRST_LINE_MAX = 90
TYPE_MAX = 12
ADI_VAR = re.compile(r'\badı var\b', re.IGNORECASE)


def t(s):
    return s.strip('\n')


# ---------- 1. En zayıf 3 slot (11:00 Goof Kartları) yeniden kuruluyor: numara, tarih, saat aynı ----------

REBUILD = {
    # En iyi yanıtımız (1.676 görüntülenme) gönderiye: YDS, somut tarih + ilk adım. Linksiz: uygulama YDS iddiası taşımaz.
    456: {
        'series': 'Nasıl Yapılır?', 'topic': 'YDS', 'hook_tipi': 'fayda',
        'text': t('''
28 Mart'ta YDS'ye gireceksen bu hafta bir sabahını ayır: 80 soru, 180 dakika ⏱️

Kelime listesiyle değil, çıkmış bir sınavla başla:

1. ÖSYM'nin sitesinden çıkmış bir YDS kitapçığı indir, süre tutarak tek oturumda çöz.
2. Yanlışlarını soru tipine göre say: kelime, dilbilgisi, cloze test, çeviri, paragraf...
3. En çok puan kaybettiğin iki tipe odaklan. Mart'a kadar her pazar bir deneme çöz.

Amaç ilk denemede yüksek puan değil, nerede zorlandığını görmek.

Hedef puanın kaç? 👇
'''),
        'reply': t('''
İki not:

YDS'de yanlış doğruyu götürmüyor, boş bırakma.

Kelimeyi cümlesiyle topla: “The results are consistent with previous studies.” = Sonuçlar önceki çalışmalarla tutarlı. “consistent with” = ile tutarlı.

Tarihi başvurmadan önce ÖSYM'nin sitesinden kontrol et 💜
'''),
    },
    # #209'un kalıbı: iki kısa cümlelik ilişki sahnesi + Gen Z kelimesi + herkesin cevabı olan soru.
    457: {
        'series': 'Bunu Biliyor muydun?', 'topic': 'İngilizce', 'hook_tipi': 'merak',
        'text': t('''
Sevgili değil, arkadaş da değil. Bu hâl Oxford'un yılın kelimesi finaline kadar çıktı 🫠

“situationship” = adı konmamış ilişki: sevgili gibisiniz ama resmî değil.

“We're not dating. It's a situationship.”
= Sevgili değiliz. Adı konmamış bir şey.

Oxford 2023'te yılın kelimesi olarak “rizz”i seçti; “situationship” son dörtteydi.

Sence bir situationship en fazla kaç ay sürmeli? 😄
'''),
    },
    # Carousel'ın 5 sorusu zincir olarak: ana gönderi kanca + vaat, her soru ayrı parça, link yalnızca son parçada.
    458: {
        'series': 'Erasmus', 'topic': 'Erasmus', 'hook_tipi': 'fayda',
        'text': t('''
Erasmus başvurusu yaklaşıyorsa sözlü için bu 5 soruyu şimdiden sesli prova et 🔖

Ezber paragraf değil, her soruya hazır bir ilk cümle. Gerisini kendi bilgilerinle tamamlarsın.

Tarihleri kendi üniversitenin Erasmus ofisinden kontrol et. Sorular ve cevap kalıpları aşağıda 👇
'''),
        'chain': [
            t('''
1. “Why do you want to go on Erasmus?”
= Neden Erasmus'a gitmek istiyorsun?

İlk cümle:
“I want to study in an international environment and improve my English.”
= Uluslararası bir ortamda okumak ve İngilizcemi geliştirmek istiyorum.

Sonra bölümünden somut bir neden ekle.
'''),
            t('''
2. “Why did you choose this university?”
= Neden bu üniversiteyi seçtin?

“It offers courses that aren't available at my university.”
= Benim üniversitemde olmayan dersler sunuyor.

Dersin adını söylersen cevabın ezber gibi durmaz.
'''),
            t('''
3. “How will it help your studies?”
= Derslerine nasıl katkı sağlayacak?

“It will give me a different perspective on my field.”
= Alanıma farklı bir bakış açısı kazandıracak.

Bir örnekle bitir: bir ders ya da bir proje.
'''),
            t('''
4. “How will you deal with problems abroad?”
= Yurt dışında sorunlarla nasıl başa çıkacaksın?

“I'm used to solving problems on my own.”
= Sorunları kendi başıma çözmeye alışkınım.

Kısa bir örnek ekle: tek başına çıktığın bir yolculuk, bir yaz işi.
'''),
            t('''
5. “Tell us about yourself.”
= Bize kendinden bahset.

Üç cümle yeter: şimdi, geçmiş, gelecek.
“I'm a third-year engineering student.”
“Last summer, I volunteered at a film festival.”
“After graduation, I want to work abroad.”
'''),
            t('''
Soruyu anlamazsan donma, sor:
“Could you repeat the question, please?”
= Soruyu tekrar eder misiniz?

Sormak, sessiz kalmaktan iyidir. Erasmus için hangi ülkeyi düşünüyorsun? 👇
'''),
            t('''
Cevaplarını sesli prova etmek için LINGOOF'ta Erasmus+ yolu var: önce hazırlan, sonra Goof'la prova yap 💜 {LINK}
'''),
        ],
    },
}


# ---------- 2. Yeni açılışlar (tam metin; ilk yorum, medya ve diğer alanlar aynı kalır) ----------

REWRITE = {
    224: ('sahne', t('''
Yabancı arkadaşın yazdı: “What are you watching right now?” Ekrana bakma, soru başka 📺

= Şu sıralar ne izliyorsun?

Dizi sohbetinde “right now” = bu aralar. Şu saniye ekranda ne var diye değil, hangi diziyi takip ettiğini soruyor 😄

Şöyle başlayabilirsin:
“I'm watching... It's about...”

Cevabını yorumlara İngilizce yaz, Goof'un cevabı ilk yorumda 💜
''')),
    225: ('fayda', t('''
Dizi izlerken konuşma pratiği yapmanın en kolay yolu: duraklat tuşu ⏸️

1. Altyazıyı İngilizceye çevir.
2. Hoşuna giden bir replik mi geldi? Durdur.
3. O cümleyi aynı tonla bir kez sesli söyle.
4. Devam et.

Haftanın sesli görevi: Bu hafta izlediğin her bölümden en az bir cümleyi böyle yakala. Dizi keyfin sesli pratiğe dönüşür 💜

Bu akşam hangi diziyle başlıyorsun? 🎬
''')),
    228: ('soru', t('''
“Don't spoiler me!” doğru bir cümle mi? 🍿

Yabancı arkadaşlarınla olan grupta herkes dizinin son bölümünü konuşuyor. Sen daha izlemedin ve hemen bunu yazıyorsun.

Doğru mu, yanlış mı? 🤔 Tahminini yorumlara yaz, cevap ilk yorumda 👇
''')),
    230: ('soru', t('''
Bir şey söyledin, arkadaşın “No way!” dedi. Şaşırdı mı, reddetti mi? 🎙️

İki kelime, iki zıt anlam. Bütün fark tonda.

Şaşkınlık:
“I got the job!” – “No way! That's amazing!”
= Yok artık! Harika!

Ret:
“Can I borrow your car?” – “No way!”
= Hayatta olmaz!

Şaşkınlıkta ses uzar ve yükselir: “No waaay!” Reddederken kısa ve net söylenir.

Sen en son neye “No way!” dedin?
''')),
    232: ('sahne', t('''
Erasmus arkadaşınla görüntülü konuşuyorsun, tam en heyecanlı yerde görüntü donuyor 📶

Sesi de kesik kesik geliyor. İki cümle yeter:
“Your screen froze!” = Görüntün dondu!
“You're breaking up.” = Sesin gidip geliyor.

“break up” sevgililer için “ayrılmak” demek ama burada sadece bağlantı kötü 😄

Alternatif: “You keep cutting out.” = Sesin sürekli kesiliyor.
''')),
    237: ('soru', t('''
Mülakatta “I'm lowkey nervous” dersen ne olur? 👔

Cümle yanlış değil, sadece yeri yanlış. Aynı duygu, iki ortam:

Arkadaşına mesajda:
“I'm lowkey nervous about tomorrow.”

İş görüşmesinde:
“I'm a little nervous, but I'm really excited about this opportunity.”

Kural basit: Mesajda, yorumda, arkadaş arasında argo serbest. Mülakatta, e-postada, sunumda sade ve düzgün cümleler.

Sen mülakattan önce nasıl hissedersin? İngilizce yaz 👇
''')),
    479: ('merak', t('''
Fotoğrafta kameraya bakmıyormuş gibi poz veren arkadaşın aslında “farming” yapıyor 😎

“aura farming” = havalı, karizmatik görünmek için bilerek poz vermek, “aura” toplamak.

Cambridge Dictionary 2026'da sözlüğe ekledi; kelime 2025'te Oxford'un yılın kelimesi kısa listesindeydi.

“He's not even looking at the camera. Pure aura farming.”

Arkadaş grubunda en çok aura farming yapan kim? 😄
''')),
    249: ('fayda', t('''
Dizi izlerken duyacağın 7 ifadeyi tek karta topladık, kaydet 🔖

Haftanın özeti: dizi ve internet İngilizcesi. Bir sonraki bölümde kulağın yakalayacak 🎬

Hangisini en çok duyuyorsun? Numarasını yaz 💜
''')),
}


def in_week(p):
    return WEEK[0] <= p['date'] <= WEEK[1]


def main():
    posts = load('posts.json')
    state = load('state.json')
    cfg = load('config.json', {})
    done = set(state['posted']) | {str(n) for n in state['skipped']}
    by_n = {p['n']: p for p in posts}
    changed = {'slot': 0, 'açılış': 0}
    skipped = []

    for n, spec in REBUILD.items():
        p = by_n.get(n)
        if p is None or not in_week(p):
            sys.exit(f'#{n} planda yok ya da {WEEK[0]}–{WEEK[1]} haftasında değil')
        if str(n) in done:
            skipped.append(n)
            continue
        new = {'n': n, 'date': p['date'], 'time': p['time'], **spec}
        if p != new:
            p.clear()
            p.update(new)
            changed['slot'] += 1

    for n, (tip, text) in REWRITE.items():
        p = by_n.get(n)
        if p is None or not in_week(p):
            sys.exit(f'#{n} planda yok ya da {WEEK[0]}–{WEEK[1]} haftasında değil')
        if str(n) in done:
            skipped.append(n)
            continue
        if p['text'] != text or p.get('hook_tipi') != tip:
            p['text'], p['hook_tipi'] = text, tip
            changed['açılış'] += 1

    posts.sort(key=lambda p: (p['date'], p['time'], p['n']))
    (ROOT / 'posts.json').write_text(json.dumps(posts, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'Güncellendi: {changed["slot"]} slot yeniden kuruldu, {changed["açılış"]} açılış yeniden yazıldı.')
    if skipped:
        print(f'Paylaşılmış ya da atlanmış olduğu için dokunulmadı: {", ".join(f"#{n}" for n in sorted(skipped))}')

    # ---------- 3. Denetim (yalnızca bu hafta, paylaşılmamış gönderiler) ----------
    week = [p for p in posts if in_week(p) and str(p['n']) not in done]
    problems = []
    for p in week:
        for label, x in [('metin', p.get('text', '')), ('ilk yorum', p.get('reply') or ''),
                         *((f'zincir {i}', c) for i, c in enumerate(p.get('chain') or [], 1))]:
            n_len = threads_len(fill(x, cfg, p['n']))
            if n_len > LIMIT:
                problems.append(f'#{p["n"]} {label} {n_len} > {LIMIT}')
        if '{LINK}' in p.get('text', ''):
            problems.append(f'#{p["n"]}: link ana metinde')
        if p['n'] in REBUILD or p['n'] in REWRITE:
            first = ilk_satir(p['text'])
            if len(first) > FIRST_LINE_MAX:
                problems.append(f'#{p["n"]}: ilk satır {len(first)} karakter > {FIRST_LINE_MAX}')
    links = {}
    for p in week:
        if has_link(p):
            links.setdefault(p['date'], []).append(p['n'])
    problems += [f'{d}: {len(ns)} linkli gönderi {ns}' for d, ns in sorted(links.items()) if len(ns) > 1]
    chains = [p['n'] for p in week if p.get('chain')]
    if not 1 <= len(chains) <= 2:
        problems.append(f'haftada {len(chains)} zincir (1–2 olmalı)')
    types = {}
    for p in week:
        types[p.get('hook_tipi')] = types.get(p.get('hook_tipi'), 0) + 1
    if len(types) < 4:
        problems.append(f'haftada yalnızca {len(types)} kanca tipi')
    problems += [f'{k}: {v} gönderi > {TYPE_MAX}' for k, v in types.items() if v > TYPE_MAX]
    adi_var = [p['n'] for p in week if ADI_VAR.search(ilk_satir(p['text']))]
    if len(adi_var) > 2:
        problems.append(f'“adı var” açılışı {len(adi_var)} kez: {adi_var}')
    videos = [p['n'] for p in week if media_kind(p) == 'video']

    print(f'Hafta {WEEK[0]} – {WEEK[1]}: {len(week)} gönderi · zincir {chains} · video {len(videos)} {videos} · '
          f'linkli gün {len(links)}')
    print('Kanca tipleri: ' + ', '.join(f'{k} {v}' for k, v in sorted(types.items(), key=lambda kv: -kv[1])))
    print('Denetim: ' + ('sorun yok.' if not problems else f'{len(problems)} sorun'))
    for x in problems:
        print('  - ' + x)
    if problems:
        sys.exit(1)


if __name__ == '__main__':
    main()
