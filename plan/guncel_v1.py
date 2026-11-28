#!/usr/bin/env python3
"""Güncel içerik planı (29 Kasım 2026): Aralık'taki klasik örnekleri gerçek, güncel ve işe yarayan içerikle değiştirir.

Neden: Plan "I am agree", "I have 25 years old", "bored/boring", "sympathetic/sempatik", "raining cats and dogs",
"when pigs fly", "Long time no see", "Bless you", "in/on/at" gibi Türkçe İngilizce sayfalarında binlerce kez
paylaşılmış örneklerle doluydu. Kurallar ICERIK_STANDARDI.md'de. Bu betik:

- 13:00 videolarını (#400–431) ve 31 Aralık kapanışını (#293) yeni Goof 2.0 videolarıyla (g01–g33) değiştirir.
- Carousel'ları (#450–462, #433, #193) yeni carousel'larla (k01–k15) değiştirir.
- "Bunu biliyor muydun?" serisini (#470–485) güncel ve doğrulanmış bilgilerle yeniler (2026 yılın kelimeleri,
  TOEFL'ın 1–6 ölçeği, ÖSYM 2027 dil sınavı takvimi...).
- Haftalık temaları yeniler: 30 Kasım haftası Work & Travel, 7 Aralık haftası 2026'nın İngilizcesi,
  21 Aralık haftası Erasmus. Dizi ve yılsonu haftalarında yalnızca eskiyen gönderiler değişir.
- Özet kartları (th-guncel, th-erasmus, th-yil) yeni içerikle; günde en fazla bir link kuralı korunur.

Kullanım: python3 plan/guncel_v1.py  (posts.json'u yerinde günceller; paylaşılmış gönderilere dokunmaz; tekrar çalıştırılabilir)
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IG_POSTS = Path('/home/claude/lingoof-instagram-bot/posts.json')
START = '2026-11-29'

posts = json.loads((ROOT / 'posts.json').read_text(encoding='utf-8'))
state = json.loads((ROOT / 'state.json').read_text(encoding='utf-8'))
done = set(state['posted']) | {str(n) for n in state['skipped']}
by_n = {p['n']: p for p in posts}
ig_alts = {}
if IG_POSTS.exists():
    for p in json.loads(IG_POSTS.read_text(encoding='utf-8')):
        if p.get('src_id') and p.get('alt_texts'):
            ig_alts[p['src_id']] = p['alt_texts']

CTA = {
    'prova': "Bu sahneyi LINGOOF'ta Goof'la sesli prova edebilirsin: Goof Talk AI'da sen konuşursun, Goof cevap verir 🎙️ Ücretsiz indir: {LINK}",
    'hata': "LINGOOF'ta hata yap, Goof nedenini Türkçe açıklasın. A1'den C1'e dersler, ilk dersler ücretsiz 💜 {LINK}",
    'sik': "Her şık için Türkçe açıklama ve Goof'la sesli prova: LINGOOF'u ücretsiz indir 👉 {LINK}",
    'yurt': "Erasmus+, Work & Travel ve iş görüşmesi yolları LINGOOF'ta: önce hazırlan, sonra Goof'la prova yap 💜 {LINK}",
    'genel': "LINGOOF: A1'den C1'e İngilizce, her şık için Türkçe açıklama, Goof'la sesli prova. İlk dersler ücretsiz 💜 {LINK}",
}
SERI = "Her pazartesi, çarşamba, cuma ve pazar 11:00'de yeni bir “Bunu biliyor muydun?” geliyor. Kaçırmamak için takip et 💜"

# ---------- 13:00 Goof 2.0 videoları: (n, tarih, id, konu, metin, spoiler'lar, cta, kısa ad, video açıklaması) ----------
REELS = [
 (400, '2026-11-29', 'g01-quiz-mogging', 'İngilizce',
  "Collins Sözlüğü 2026'nın kelimesini seçti: “mogging”\n\nSence ne demek?\nA) Birini gölgede bırakmak\nB) Birini soymak\n\n"
  "Cevap: A. “mog” = fark atmak, gölgede bırakmak. Gen Z bunu çoğu zaman şakayla kullanıyor: “Your cupcakes mogged mine.” "
  "B'deki soygun “mugging”, tek harf fark.\n\nBu yıl seni ne mogladı? 😄",
  ["A. “mog” = fark atmak, gölgede bırakmak. Gen Z bunu çoğu zaman şakayla kullanıyor: “Your cupcakes mogged mine.” B'deki soygun “mugging”, tek harf fark."],
  None, "Collins'in 2026 kelimesi: mogging", "Goof'lu mini test: Collins'in 2026 kelimesi “mogging” birini gölgede bırakmak mı, soymak mı?"),
 (401, '2026-11-30', 'g02-pov-mulakat', 'Work and Travel',
  "Work & Travel işveren mülakatı, Zoom açık. İlk soru: “So, tell me about yourself.”\n\nÇoğumuzun refleksi: “My name is Ece. I'm 21.”\n\n"
  "Ezber gibi duruyor. Ne yaptığını ve neden bu işe uygun olduğunu söyle:\nI study tourism, and I love working in a team!\n\n"
  "Sen ilk cümleni nasıl kurardın? Yaz, bakalım.",
  ["I study tourism, and I love working in a team!"], 'yurt', "Work & Travel mülakatında ilk cümle",
  "Goof'lu sahne: Work & Travel mülakatında “Tell me about yourself” sorusuna ezber yerine doğal cevap."),
 (402, '2026-12-01', 'g03-quiz-cooked', 'İngilizce',
  "Sınav yarın, daha başlamadın. Yabancı arkadaşın yazıyor: “Ready for tomorrow?”\nCevabın: “I'm cooked.”\n\nNe demek?\n"
  "A) Yemek yaptım.\nB) Yandım, işim bitti.\n\nCevap: B. Gen Z İngilizcesinde “cooked” = yandım, işim bitti. Yorgunluk için de olur: “Long day. I'm cooked.”\n\n"
  "Bu hafta en çok ne zaman “I'm cooked” dedin? 😅",
  ["B. Gen Z İngilizcesinde “cooked” = yandım, işim bitti. Yorgunluk için de olur: “Long day. I'm cooked.”"], None, "“I'm cooked” ne demek?",
  "Goof'lu mini test: “I'm cooked” yemek yaptım mı demek, yandım mı?"),
 (403, '2026-12-02', 'g04-urun-mute', 'İngilizce',
  "Uygulamadan bir sahne. Online derstesin, hocan sesleniyor. Boşluğu doldur:\n“Sorry, you're ___ mute!”\non / in / at\n\n"
  "Seçtin mi? Cevap: on. “You're on mute” = mikrofonun kapalı, dilsiz demek değil. Açınca: “Sorry, I was on mute.”\n\n"
  "LINGOOF'ta yanlış şıkkı seçince Goof nedenini Türkçe açıklıyor. Online derste en çok neye takılıyorsun?",
  ["on. “You're on mute” = mikrofonun kapalı, dilsiz demek değil. Açınca: “Sorry, I was on mute.”"], 'sik', "uygulamadan bir sahne: on mute",
  "LINGOOF uygulamasından sahne: “on mute” boşluğu; yanlış şık seçilince Goof Türkçe açıklıyor."),
 (404, '2026-12-03', 'g05-nasil-nazar', 'İngilizce Konuşma',
  "“Nazar değmesin” İngilizcede nasıl denir?\n\n“Let the evil eye not touch!” dersen kimse anlamaz. Native böyle der:\n"
  "Knock on wood! (ABD)\nTouch wood! (İngiltere)\nDon't jinx it! (Uğursuzluk getirme!)\n\n“My exams have gone well so far, knock on wood!”\n\n"
  "Sen en son neye “nazar değmesin” dedin? 🧿",
  [], None, "“Nazar değmesin” nasıl denir?", "Goof'lu animasyon: “Nazar değmesin” için üç doğal İngilizce karşılık."),
 (405, '2026-12-04', 'g06-pov-down', 'İngilizce Konuşma',
  "Erasmus grup sohbetine mesaj düştü: “Pizza tonight. Who's down?”\n\nAşağıda mısın diye sormuyorlar. “Who's down?” = Kim var?\n\n"
  "Katılıyorsan ne yazarsın?\nI'm down! What time?\n\nKatılmıyorsan: “I'll pass this time.” Sen en son neye “I'm down!” dedin?",
  ["I'm down! What time?"], 'yurt', "“Who's down?” sorusuna cevap", "Goof'lu sahne: grup sohbetinde “Who's down?” sorusuna “I'm down! What time?” cevabı."),
 (406, '2026-12-05', 'g07-hata-return', 'İş İngilizcesi',
  "Stajdasın, toplantıya giriyorsun. Müdürüne yazıyorsun:\n“I'll return you after the meeting.”\n\nBir sorun var. Bulabildin mi?\n"
  "Doğrusu: I'll get back to you after the meeting. “return” birini değil, bir şeyi iade etmek demek.\n\n"
  "E-postada da aynı tuzak: “Sorry for the late return” değil, “Sorry for the late reply.” Senin en çok çevirmekte zorlandığın plaza cümlesi hangisi?",
  ["I'll get back to you after the meeting. “return” birini değil, bir şeyi iade etmek demek."], 'hata', "“Dönüş yaparım” nasıl denir?",
  "Goof'lu animasyon: “I'll return you” düzeltilip “I'll get back to you” oluyor."),
 (407, '2026-12-06', 'g08-quiz-imgood', 'İngilizce Konuşma',
  "Kafedesin. Garson soruyor: “More coffee?”\nSen: “I'm good!”\n\nKahve gelir mi?\n\n"
  "Gelmez. Bir teklife “I'm good” demek “Hayır, teşekkürler, gerek yok” demek. İstiyorsan: “Yes, please!”\n\nBunu ilk duyduğunda sen de şaşırmış mıydın?",
  ["Gelmez. Bir teklife “I'm good” demek “Hayır, teşekkürler, gerek yok” demek. İstiyorsan: “Yes, please!”"], None, "“I'm good” evet mi, hayır mı?",
  "Goof'lu mini test: garsona “I'm good” demek evet mi, hayır mı?"),
 (408, '2026-12-07', 'g09-pov-offline', 'İş İngilizcesi',
  "Teams toplantısı uzadı. Müdürün: “Let's take this offline.”\n\nSence ne demek? İnterneti kapat mı?\n\n"
  "Cevap: Bu konuyu şimdi değil, toplantıdan sonra ayrıca konuşalım. Doğal cevap: “Sure, let's talk after the call.”\n\n"
  "Online toplantılarda en çok hangi İngilizce cümleyi duyuyorsun?",
  ["Bu konuyu şimdi değil, toplantıdan sonra ayrıca konuşalım. Doğal cevap: “Sure, let's talk after the call.”"], 'prova', "“Let's take this offline” ne demek?",
  "Goof'lu sahne: “Let's take this offline”, toplantıdan sonra konuşalım demek."),
 (409, '2026-12-08', 'g10-vs-2026', 'İngilizce',
  "Ders kitabı İngilizcesi vs 2026 İngilizcesi:\n\nÇok iyiydi: It was very good. → That slaps!\nYalan söylüyorsun: You are lying. → That's cap!\n"
  "Tam odaklandım: I am very focused. → I'm locked in.\n\n“No cap” da “yalansız, cidden” demek. Küçük not: bunlar arkadaş arası; mülakatta ders kitabı daha güvenli 😄\n\n"
  "Hangisini dizide duymuştun?",
  [], None, "ders kitabı vs 2026 İngilizcesi", "Goof'lu animasyon: ders kitabı cümleleri ve 2026'da gerçekten kullanılan karşılıkları."),
 (410, '2026-12-09', 'g11-hata-voice', 'İngilizce',
  "Arkadaşına yazıyorsun: “Let me throw you a voice.”\n\nBu cümlede iki hata var. Bulabildin mi?\n"
  "Doğrusu: Let me send you a voice note. Sesli mesaj atılmaz, gönderilir; “voice” tek başına da eksik kalır.\n\n"
  "Konum için de aynı: “Konum at” = Drop me a pin! Sen yazmayı mı seversin, ses atmayı mı? 🎙️",
  ["Let me send you a voice note. Sesli mesaj atılmaz, gönderilir; “voice” tek başına da eksik kalır."], 'hata', "“Ses atarım” nasıl denir?",
  "Goof'lu animasyon: “Let me throw you a voice” düzeltilip “Let me send you a voice note” oluyor."),
 (411, '2026-12-10', 'g12-quiz-giving', 'İngilizce',
  "Arkadaşın yeni kombinini gönderdi. Yorumun: “It's giving 90s!”\n\nNe demek?\nA) 90'ları veriyor.\nB) Tam 90'lar havası var.\n\n"
  "Cevap: B. “It's giving…” bir şeyin havasını anlatır. Tek başına da olur: “It's giving main character.” = Başrol enerjisi var.\n\n"
  "Bugünkü kombinini İngilizce tek cümleyle anlat.",
  ["B. “It's giving…” bir şeyin havasını anlatır. Tek başına da olur: “It's giving main character.” = Başrol enerjisi var."], None, "“It's giving…” ne demek?",
  "Goof'lu mini test: “It's giving…” veriyor mu demek, havası var mı?"),
 (412, '2026-12-11', 'g13-nasil-bittim', 'İngilizce Konuşma',
  "“Bittim” İngilizcede tek kelime değil, üç ayrı cümle:\n\nGülmekten bittim: I'm dead!\nYorgunluktan bittim: I'm exhausted.\nYandım, işim bitti: I'm cooked.\n\n"
  "“I finished!” dersen sadece işini bitirmiş olursun 😄\n\nBu hafta hangisi sendin: 1, 2, 3?",
  [], 'genel', "“Bittim” nasıl denir?", "Goof'lu animasyon: “Bittim” için üç ayrı İngilizce karşılık."),
 (413, '2026-12-12', 'g14-pov-unc', 'İngilizce',
  "Gen Z stajyer sana yazdı: “Okay unc, whatever you say.”\n\nAmcası olduğunu mu düşünüyor? Hayır.\n"
  "“unc” = uncle'ın kısası; birini “eski kafalı, yaşı geçmiş” diye tatlı tatlı iğnelemek.\n\n"
  "Dictionary.com'un 2026 yılın kelimesi kısa listesindeydi. Cevap: “Unc? I'm literally 27!” Sana en son kim “yaşlandın” dedi? 😅",
  ["“unc” = uncle'ın kısası; birini “eski kafalı, yaşı geçmiş” diye tatlı tatlı iğnelemek."], None, "biri sana “unc” derse",
  "Goof'lu sahne: “Okay unc” mesajı ve “unc” kelimesinin anlamı."),
 (414, '2026-12-13', 'g15-urun-experience', 'Work and Travel',
  "Uygulamadan bir sahne. Work & Travel mülakatındasın. Boşluğu doldur:\n“I have experience ___ sales.”\nin / about / at\n\n"
  "Seçtin mi? Cevap: in. Deneyimin alanı “in” ile söylenir: experience in sales, in customer service, in teaching.\n\n"
  "LINGOOF'ta Work & Travel ve iş görüşmesi yolları var: yanlış şıkta Goof nedenini Türkçe açıklıyor, sonra sesli prova. Senin deneyimin hangi alanda?",
  ["in. Deneyimin alanı “in” ile söylenir: experience in sales, in customer service, in teaching."], 'yurt', "uygulamadan bir sahne: experience in",
  "LINGOOF uygulamasından sahne: “experience in” boşluğu; yanlış şıkta Goof Türkçe açıklıyor."),
 (415, '2026-12-14', 'g16-quiz-fobo', 'İngilizce',
  "FOMO'yu biliyorsun: fear of missing out, bir şeyleri kaçırma korkusu.\n\nPeki FOBO ne?\nA) Offline kalma korkusu\nB) Gereksiz kalma korkusu\n\n"
  "Cevap: B. FOBO = fear of becoming obsolete: işini yapay zekânın yapacağı, gereksiz kalma korkusu. Cambridge Dictionary, 2026 kelimesini (human) açıklarken FOBO'yu izlenecek kelimeler arasında saydı.\n\n"
  "Sende FOBO var mı?",
  ["B. FOBO = fear of becoming obsolete: işini yapay zekânın yapacağı, gereksiz kalma korkusu. Cambridge Dictionary, 2026 kelimesini (human) açıklarken FOBO'yu izlenecek kelimeler arasında saydı."],
  None, "FOMO değil, FOBO", "Goof'lu mini test: FOBO ne demek?"),
 (416, '2026-12-15', 'g17-nasil-lafsokmak', 'İngilizce Konuşma',
  "“Laf sokmak” İngilizcede nasıl denir? “Insert a word” değil 😄\n\nBana laf soktu: She threw shade at me.\nLaf mı soktun?: Was that a dig?\nAlınma ama…: No shade, but…\n\n"
  "“No shade, but your playlist is a bit mid.” = Alınma ama playlist'in biraz vasat.\n\nSana en son kim laf soktu? İngilizce anlat.",
  [], None, "“Laf sokmak” nasıl denir?", "Goof'lu animasyon: “Laf sokmak” için üç İngilizce karşılık."),
 (417, '2026-12-16', 'g18-pov-email', 'İş İngilizcesi',
  "Hocandan e-posta geldi: “Per my last email, the deadline was Friday.”\n\nTeşekkür mü edersin?\n"
  "Etme. “Per my last email” kibar görünür ama anlamı: “Zaten yazmıştım, okumadın mı?”\n\nDoğru cevap: “So sorry! I'll send it today.”\n\n"
  "Okul ya da iş e-postalarında en çok hangi kalıp kafanı karıştırıyor?",
  ["Etme. “Per my last email” kibar görünür ama anlamı: “Zaten yazmıştım, okumadın mı?”"], None, "“Per my last email” ne demek?",
  "Goof'lu sahne: “Per my last email” e-postası ve doğru cevap."),
 (418, '2026-12-17', 'g19-quiz-grass', 'İngilizce',
  "Biri sana “Go touch grass” yazdı.\n\nNe demek?\nA) Bahçeye çık, çimlere dokun.\nB) Ekranı bırak, dışarı çık.\n\n"
  "Cevap: B. İnternetten biraz uzaklaş, gerçek hayata dön. Çoğu zaman internette fazla tartışan birine söylenir: “You've been online for nine hours. Go touch grass.”\n\n"
  "En son ne zaman telefonsuz dışarı çıktın?",
  ["B. İnternetten biraz uzaklaş, gerçek hayata dön. Çoğu zaman internette fazla tartışan birine söylenir: “You've been online for nine hours. Go touch grass.”"],
  None, "“Go touch grass” ne demek?", "Goof'lu mini test: “Go touch grass” ne demek?"),
 (419, '2026-12-18', 'g20-hata-by', 'İngilizce',
  "Hocana yazıyorsun: “Can you send it until Friday?”\n\nBir kelime yanlış. Hangisi?\n"
  "Doğrusu: Can you send it by Friday? Son tarih için by, süren durum için until: “I'm in the library until 6.”\n\n"
  "until ile yazarsan cumaya kadar durmadan göndermesi gerekir 😄 Senin bu hafta hangi teslimin var?",
  ["Can you send it by Friday? Son tarih için by, süren durum için until: “I'm in the library until 6.”"], 'hata', "“Cuma'ya kadar”: until mi, by mı?",
  "Goof'lu animasyon: “until Friday” düzeltilip “by Friday” oluyor."),
 (420, '2026-12-19', 'g21-nasil-gaz', 'İngilizce Konuşma',
  "“Beni gaza getir” İngilizcede nasıl denir? İngilizcede de “gaz” var:\n\nBeni gaza getir: Hype me up!\n"
  "Gaza getiriyorsun beni (övüp duruyorsun): You're gassing me up!\nGaza geldim: I'm so hyped!\n\n"
  "Sınavdan, mülakattan önce seni kim gaza getiriyor? Etiketle 💜",
  [], None, "“Gaza getirmek” nasıl denir?", "Goof'lu animasyon: “Beni gaza getir” için üç İngilizce karşılık."),
 (421, '2026-12-20', 'g22-pov-cheers', 'Seyahat İngilizcesi',
  "Londra'da kapıyı tuttun, adam gülümseyip “Cheers!” dedi.\n\nKadeh mi kaldırıyor?\n"
  "Hayır. İngiltere'de “Cheers!” çoğu zaman “Sağ ol!” demek: otobüste, kasada, e-postanın sonunda bile.\n\n"
  "Cevap: “No worries!” Sen İngiltere'ye gitsen ilk nereyi görmek isterdin?",
  ["Hayır. İngiltere'de “Cheers!” çoğu zaman “Sağ ol!” demek: otobüste, kasada, e-postanın sonunda bile."], 'yurt', "İngiltere'de “Cheers!”",
  "Goof'lu sahne: İngiltere'de “Cheers!” teşekkür demek."),
 (422, '2026-12-21', 'g23-hata-flatmate', 'Erasmus',
  "Erasmus'ta yeni tanıştığın birine: “I live with my home friend.”\n\nBir sorun var. Bulabildin mi?\n"
  "Doğrusu: I live with my flatmate. İngiltere'de flatmate ya da housemate, ABD'de roommate.\n\n"
  "İngiltere'de “roommate” aynı odayı paylaştığın kişi. Erasmus'ta kaç kişiyle yaşamak isterdin?",
  ["I live with my flatmate. İngiltere'de flatmate ya da housemate, ABD'de roommate."], None, "“Ev arkadaşı” nasıl denir?",
  "Goof'lu animasyon: “home friend” düzeltilip “flatmate” oluyor."),
 (423, '2026-12-22', 'g24-quiz-k', 'İngilizce',
  "Yabancı arkadaşına uzun bir mesaj attın. Cevap: “k.”\n\nSence nasıl bir “tamam”?\nA) Tamam, harika!\nB) Tamam. (soğuk, kırgın)\n\n"
  "Cevap: B. Tek harf ve noktalı “k.” çoğu zaman soğuk okunur. Sıcak hali: “ok!” ya da “sounds good!” Nokta bile tonu değiştirir: “Sure.” ciddi, “Sure!” samimi.\n\n"
  "Sen “k.” alınca ne düşünürsün?",
  ["B. Tek harf ve noktalı “k.” çoğu zaman soğuk okunur. Sıcak hali: “ok!” ya da “sounds good!” Nokta bile tonu değiştirir: “Sure.” ciddi, “Sure!” samimi."],
  None, "mesajda “k.” ne anlatır?", "Goof'lu mini test: mesajda “k.” sıcak mı, soğuk mu?"),
 (424, '2026-12-23', 'g25-pov-vize', 'Work and Travel',
  "Work & Travel vize görüşmesi. Memur soruyor: “What will you do in the US?”\n\nPanik cevabı: “Ehm… I will go… work… maybe travel?”\n\n"
  "Kısa ve net söyle: ne iş, nerede.\nI'll be working as a lifeguard in Virginia this summer.\n\n"
  "“When will you come back?” gelirse: “In September, before my semester starts.” Görüşmen ne zaman?",
  ["I'll be working as a lifeguard in Virginia this summer."], 'yurt', "vize görüşmesinde ilk soru",
  "Goof'lu sahne: vize görüşmesinde “What will you do in the US?” sorusuna kısa ve net cevap."),
 (425, '2026-12-24', 'g26-vs-b1c1', 'İngilizce',
  "Aynı cümle, iki seviye: B1 vs C1\n\nBence: I think… → If you ask me…\nÇok önemli: very important → crucial\n"
  "Bilmiyorum: I don't know. → I'm not sure. Let me double-check.\n\nC1 zor kelimeler değil, doğru kalıplar demek. Mülakatta hangisini kullanacaksın?",
  [], 'genel', "aynı cümle: B1 vs C1", "Goof'lu animasyon: aynı cümlenin B1 ve C1 halleri."),
 (426, '2026-12-25', 'g27-nasil-kiyamam', 'İngilizce Konuşma',
  "“Kıyamam” İngilizcede nasıl denir? “I can't mince you” değil 😂\n\nTatlı bir şey görünce: Aww, bless! (İngiltere)\n"
  "Birine üzülünce: Aww, poor thing!\nBiri incelik yapınca: That's so sweet!\n\nSenin en çok “kıyamam” dediğin şey ne? 🐶",
  [], 'genel', "“Kıyamam” nasıl denir?", "Goof'lu animasyon: “Kıyamam” için üç İngilizce karşılık."),
 (427, '2026-12-26', 'g28-quiz-crashout', 'İngilizce',
  "Arkadaşın park yeri kavgası videosu attı: “He totally crashed out.”\n\nNe demek?\nA) Kaza yaptı.\nB) Sinirden kendini kaybetti.\n\n"
  "Cevap: B. Gen Z İngilizcesinde crash out = sinirden kendini kaybedip olay çıkarmak. Not: İngiltere'de “I crashed out on the sofa” ise “koltukta sızıp kaldım” demek.\n\n"
  "En son neye crash out olmana ramak kaldı? 😄",
  ["B. Gen Z İngilizcesinde crash out = sinirden kendini kaybedip olay çıkarmak. Not: İngiltere'de “I crashed out on the sofa” ise “koltukta sızıp kaldım” demek."],
  None, "“crash out” ne demek?", "Goof'lu mini test: “crash out” kaza yapmak mı, kendini kaybetmek mi?"),
 (428, '2026-12-27', 'g29-urun-available', 'Work and Travel',
  "Uygulamadan bir sahne. Work & Travel işverenin soruyor: “When are you available?” Boşluğu doldur:\n“I'm available ___ June 15.”\nfrom / since / at\n\n"
  "Seçtin mi? Cevap: from. Başlangıç tarihi from ile söylenir; since geçmişten bugüne süren şeyler için: “I've lived here since 2020.”\n\n"
  "Sen hangi tarihten itibaren müsaitsin? İngilizce yaz.",
  ["from. Başlangıç tarihi from ile söylenir; since geçmişten bugüne süren şeyler için: “I've lived here since 2020.”"], 'sik', "uygulamadan bir sahne: available from",
  "LINGOOF uygulamasından sahne: “available from” boşluğu; yanlış şıkta Goof Türkçe açıklıyor."),
 (429, '2026-12-28', 'g30-pov-sorular', 'İş İngilizcesi',
  "Mülakatın sonu. İşveren soruyor: “Do you have any questions for us?”\n\n“No, thank you” deyip kapatma. Bir soru sormak ilgini gösterir:\n"
  "What does a typical day look like?\nWhat do you like most about working here?\nWhat are the next steps?\n\nSen hangisini sorardın?",
  [], 'yurt', "mülakatın son sorusu", "Goof'lu sahne: mülakatın sonunda “Do you have any questions for us?” sorusuna güçlü cevap."),
 (430, '2026-12-29', 'g31-nasil-darisi', 'İngilizce Konuşma',
  "“Darısı başına” İngilizcede nasıl denir? “Millet to your head” değil 😂 (darı = millet)\n\nNişanda, düğünde: You're next!\n"
  "Biri bir şey alınca: Hope you get one too!\nBekleyen birine: Fingers crossed!\n\n2027'de kime “darısı başına” diyeceksin?",
  [], None, "“Darısı başına” nasıl denir?", "Goof'lu animasyon: “Darısı başına” için üç İngilizce karşılık."),
 (431, '2026-12-30', 'g32-nasil-ohsun', 'İngilizce Konuşma',
  "“Oh olsun!” İngilizcede nasıl denir?\n\nOh olsun sana: Serves you right!\nHak ettin: You had it coming!\nİşte karma: That's karma!\n\n"
  "Kibarı yok bunun 😄 2026'da kime “serves you right” dedin?",
  [], None, "“Oh olsun” nasıl denir?", "Goof'lu animasyon: “Oh olsun” için üç İngilizce karşılık."),
]

# ---------- Carousel'lar: (n, tarih, saat, id, konu, metin, cta) ----------
CAROUSELS = [
 (450, '2026-12-01', '11:00', 'k01-wat-mulakat', 'Work and Travel',
  "Work & Travel 2027 için işveren mülakatın yaklaşıyorsa kaydet 🔖\n\nSorulabilecek 5 soru ve her birine kısa, doğal bir cevap: kendini anlat, neden bu iş, deneyim, zor müşteri, tarihler. Sonda mini test var.\n\n"
  "Mülakatın ne zaman? En çok hangi soru korkutuyor?", 'yurt'),
 (451, '2026-12-03', '11:00', 'k02-toplanti', 'İş İngilizcesi',
  "Online derste, stajda, iş toplantısında kamera açıkken lazım olan 5 cümle 💻\n\nSorry, I was on mute · Can everyone see my screen? · You froze · I'll drop the link in the chat · Let's take this offline\n\n"
  "Online toplantıda başına gelen en garip şey ne?", 'prova'),
 (452, '2026-12-05', '11:00', 'k03-yilin-kelimeleri', 'İngilizce',
  "Sözlükler 2026'nın kelimelerini seçti 🏆\n\nCambridge: human · Collins: mogging · Dictionary.com: maxxing (kısa listede unc da vardı) · Cambridge'in izlenecek kelimesi: FOBO\n\n"
  "Anlamları ve gerçek cümlelerde kullanımları kartlarda. Sence 2026'nın kelimesi ne olmalıydı?", None),
 (193, '2026-12-06', '21:00', 'k15-wat-iste', 'Work and Travel',
  "Work & Travel haftasının özeti 🌊 İşin ilk haftasında lazım olacak 5 cümle: eğitim, anlamadığında, mola, vardiya, müşteri. Sonda mini test var.\n\n"
  "Kaydet 🔖 Haziranda lazım olacak.\n\nHangi işte çalışmak istiyorsun: cankurtaran, barista, otel?", None),
 (453, '2026-12-08', '11:00', 'k04-mesaj', 'İngilizce',
  "Yabancı arkadaşın “ngl”, “wyd”, “lmk” yazdı ve sen dondun mu? 📱\n\nngl = not gonna lie · wyd = what (are) you doing · lmk = let me know · omw = on my way · fr = for real\n\n"
  "Hepsi örnek mesaj ve cevabıyla kartlarda. Sen en çok hangisini görüyorsun?", 'genel'),
 (454, '2026-12-10', '11:00', 'k05-vize', 'Work and Travel',
  "Work & Travel vize görüşmesine hazırlanıyorsan kaydet 🔖\n\nSorulabilecek 5 soru ve tek cümlelik net cevaplar: amaç, iş yeri, okul, dönüş tarihi, mezuniyet sonrası. Ezber paragraf değil, kısa ve doğal cümleler.\n\n"
  "Vize görüşmesinde en çok hangi soru seni geriyor?", 'yurt'),
 (455, '2026-12-12', '11:00', 'k06-genz', 'İngilizce',
  "Dizide, TikTok'ta, yabancı arkadaşlarının mesajlarında her gün duyduğun 5 Gen Z kelimesi:\n\nlocked in · delulu · canon event · side quest · aura\n\n"
  "Anlamları ve örnek cümleler kartlarda. Küçük uyarı: bunlar arkadaş arası, mülakatta kullanma 😄 Bu hafta hangisi sendin?", 'genel'),
 (456, '2026-12-15', '11:00', 'k07-eposta', 'İş İngilizcesi',
  "İş e-postasındaki kibar kalıpların arkasında bambaşka mesajlar var 📧\n\nPer my last email = “Zaten yazmıştım” · Just following up = “Hâlâ cevap yok” · Just a gentle reminder = “Unuttun, değil mi?”\n\n"
  "Hepsi ve doğru cevap verme şekli kartlarda. Sen en çok hangisini görüyorsun?", 'genel'),
 (457, '2026-12-17', '11:00', 'k08-ofis-fiil', 'İş İngilizcesi',
  "Ofiste, e-postada, Slack'te her gün duyacağın 5 phrasal verb 💼\n\nreach out · follow up · loop in · circle back · sign off on\n\n"
  "Hepsi örnek cümle ve Türkçesiyle kartlarda. Hangisini Türkçe konuşurken de kullanıyorsun? 😄", None),
 (458, '2026-12-19', '11:00', 'k09-erasmus-sozlu', 'Erasmus',
  "Erasmus 2027–28 başvuru dönemi birçok üniversitede yaklaşıyor. Dil sınavının sözlü kısmına hazırlanıyorsan kaydet 🔖\n\n"
  "Sorulabilecek 5 soru ve doğal cevap kalıpları: neden Erasmus, neden o üniversite, katkısı, zorluklar, kendini tanıtma. Tarihleri kendi üniversitenin Erasmus ofisinden kontrol et.\n\n"
  "Erasmus için hangi ülkeyi düşünüyorsun?", 'yurt'),
 (459, '2026-12-22', '11:00', 'k10-sosyal', 'İngilizce',
  "“SS at”, “konum at”, “ses at”... Her gün dediğimiz bu cümlelerin İngilizcesi 📱\n\nSend me a screenshot · Drop me a pin · I'll send you a voice note · Post it on your story · Follow me back\n\n"
  "Başka hangisinin İngilizcesini merak ediyorsun?", 'genel'),
 (460, '2026-12-24', '11:00', 'k11-kibar-hayir', 'İngilizce Konuşma',
  "İngilizcede düz bir “No” bazen sert durur. Native'ler çoğu zaman bunları der:\n\nI'm good, thanks! · I'll pass this time · Can I take a rain check? · Maybe next time! · I'll think about it\n\n"
  "Yılbaşı davetlerinde lazım olacak. Sen en çok hangisini kullanırsın?", None),
 (461, '2026-12-26', '11:00', 'k12-yeniyil-mesaj', 'İngilizce',
  "Yeni yıl mesajını İngilizce ve doğru tonda yaz 🎆\n\nGrup sohbeti: HNY!! 2027 is our year fr\nArkadaşa: Here's to more trips together!\n"
  "Hocana: Thank you for all your support this year.\nİş yerine: Wishing you a happy and healthy 2027!\n\nBu yıl kime İngilizce mesaj atacaksın?", 'genel'),
 (462, '2026-12-29', '11:00', 'k13-hedef', 'İngilizce',
  "2027 hedefini İngilizce söyle 🎯 5 kalıp, kendi hedefinle doldur:\n\nIn 2027, I'm going to lock in. · I want to start… · I'm cutting down on… · My goal is to… · This is my glow-up year.\n\n"
  "Yorumlara 2027 hedefini İngilizce yaz, Goof cevaplasın.", 'genel'),
 (433, '2026-12-31', '13:00', 'k14-aralik-ozet', 'İngilizce',
  "Aralık'ta burada öğrendiğin 5 altın cümle, tek yerde:\n\nI'm down! · Sorry, I was on mute. · I'll get back to you. · Knock on wood! · I'm good, thanks!\n\n"
  "Kaydet, 2027'de lazım olacak. Senin bu ay en çok işine yarayan cümle hangisiydi?", None),
]

# ---------- "Bunu biliyor muydun?" (11:00): (n, tarih, metin) ----------
FACTS = [
 (470, '2026-11-30',
  "Bunu biliyor muydun? 🤖\nCambridge Dictionary'nin 2026 yılın kelimesi çok sade: “human”.\n\n"
  "Neden? Yapay zekâ çağında “insan yapımı” olmak değer kazandı. Sözlük “human-made”, “human-written” gibi kullanımların arttığını söylüyor:\n"
  "“This song is 100% human-made.” = Bu şarkı tamamen insan yapımı.\n\n"
  "Kısa listede “agent”, “analogue”, “wholesome” ve “chic” vardı. Sence bir yazıyı insanın mı yapay zekânın mı yazdığını anlayabiliyor musun?"),
 (471, '2026-12-02',
  "Bunu biliyor muydun? 📝\nTOEFL iBT artık 120 üzerinden değil. 21 Ocak 2026'dan beri puanlar 1–6 arası, yarımşar puanlık bantlarla veriliyor ve CEFR (A1–C2) seviyeleriyle hizalı.\n\n"
  "Geçiş döneminde, Ocak 2028'e kadar, belgede eski 0–120 karşılığı da yazıyor.\n\n"
  "Reading ve Listening bölümleri de artık uyarlanabilir: ilk kısımdaki performansına göre ikinci kısım zorlaşıyor ya da kolaylaşıyor.\n\n"
  "Sen hangi sınava hazırlanıyorsun: TOEFL, IELTS, YDS?"),
 (472, '2026-12-04',
  "Bunu biliyor muydun? 📅\nÖSYM'nin 28 Ekim'de yayımladığı 2027 takvimine göre dil sınavları şöyle:\n\n"
  "YÖKDİL/1: 28 Şubat 2027\nYDS/1: 28 Mart 2027\nYÖKDİL/2: 25 Temmuz 2027\nYDS/2: 21 Kasım 2027\n\n"
  "Yıl boyunca 12 e-YDS oturumu da var. Tarihler değişebilir; başvurmadan önce ÖSYM'nin sitesinden kontrol et.\n\n"
  "Sen hangisine giriyorsun? Hedef puanın kaç?"),
 (473, '2026-12-06',
  "Bunu biliyor muydun? ⚽\nCollins Sözlüğü'nün 2026 listesinde yalnızca “mogging” yoktu. İki ilginç kelime daha:\n\n"
  "“hydration break”: 2026 Dünya Kupası'nda maçlara konan su molası. Taraftarlar bunun gizli reklam arası olduğunu söyleyip dalga geçti 😄\n\n"
  "“P(doom)”: yapay zekânın insanlığın sonunu getirme ihtimaline dair tahmin. “What's your P(doom)?”\n\n"
  "Bu yıl senin en çok duyduğun yeni kelime hangisiydi?"),
 (474, '2026-12-07',
  "Bunu biliyor muydun? 🇹🇷\nBirleşmiş Milletler, 2022'de ülkemizin İngilizce adını resmî olarak “Türkiye” olarak kaydetti. "
  "Yani İngilizce bir CV'de, e-postada, başvuru formunda “Türkiye” yazabilirsin; resmî ad bu.\n\n"
  "Günlük İngilizcede birçok kişi hâlâ “Turkey” diyor; ikisini de duyarsın.\n\n“I'm from Türkiye.” = Türkiyeliyim.\n\n"
  "Sen yazarken hangisini kullanıyorsun?"),
 (475, '2026-12-09',
  "Bunu biliyor muydun? 🌦️\nBir gün tişört, ertesi gün mont... İngilizcede bunun bir adı var: “weather whiplash” = havanın bir uçtan öbür uca hızla geçmesi.\n\n"
  "Cambridge Dictionary, 2026 yılın kelimesini açıklarken bunu izlenecek kelimeler arasında saydı.\n\n"
  "“Sunny on Monday, snow on Tuesday. Talk about weather whiplash!”\n\nSenin şehrinde bu hafta hava nasıl?"),
 (476, '2026-12-11',
  "Bunu biliyor muydun? 🔢\nDictionary.com'un 2025 yılın kelimesi bir kelime bile değildi: “67” (six seven).\n\n"
  "Gen Alpha'nın okulda, oyunda, her yerde söylediği bir şaka; belli bir anlamı yok, olay da zaten bu 😄 "
  "Bu yılın (2026) seçimi ise “maxxing” oldu: bir şeyi sonuna kadar optimize etmek.\n\nSence bir sayı “kelime” sayılır mı?"),
 (477, '2026-12-13',
  "Bunu biliyor muydun? 🤓\nİngilizcede “Bosh!” “Saçmalık!” demek ve bu kelime Türkçedeki “boş”tan geliyor.\n\n"
  "1830'larda bir İngiliz romanıyla yaygınlaştı: “That's all bosh!” = Hepsi boş laf!\n\n"
  "Bugün daha çok İngiltere'de, biraz eski moda bir şakayla kullanılıyor. Sen Türkçeden İngilizceye geçmiş başka hangi kelimeyi biliyorsun?"),
 (478, '2026-12-14',
  "Bunu biliyor muydun? 💻\nCollins Sözlüğü'nün 2025 yılın kelimesi “vibe coding”di: kodu satır satır yazmak yerine yapay zekâya ne istediğini anlatarak program yapmak.\n\n"
  "“I built this app in a weekend. Pure vibe coding.”\n\n“vibe” burada his, hava: “Kodu hissiyatla yazdım” gibi.\n\nSen yapay zekâya İngilizce mi yazıyorsun, Türkçe mi?"),
 (479, '2026-12-16',
  "Bunu biliyor muydun? 😎\nCambridge Dictionary 2026'da sözlüğe “aura farming”i ekledi: havalı, karizmatik görünmek için bilerek poz vermek, “aura” toplamak. "
  "Kelime 2025'te Oxford'un yılın kelimesi kısa listesindeydi.\n\n“He's not even looking at the camera. Pure aura farming.”\n\n"
  "Arkadaş grubunda en çok aura farming yapan kim? 😄"),
 (480, '2026-12-18',
  "Bunu biliyor muydun? 📺\nCambridge Dictionary'nin 2025 yılın kelimesi “parasocial”dı: hiç tanışmadığın biriyle (bir ünlüyle, yayıncıyla, hatta bir sohbet botuyla) kurduğun tek taraflı bağ.\n\n"
  "“I have a parasocial relationship with my favourite podcaster.” = En sevdiğim podcast'çiyle tek taraflı bir bağım var.\n\nSenin parasocial ilişkin kiminle? 😄"),
 (481, '2026-12-20',
  "Bunu biliyor muydun? 🍩\nGen Z'de “yağ çekmek”in yeni adı: “glazing”. Donut'ın üstündeki şekerli kaplama (glaze) gibi, birini fazla övüp parlatmak.\n\n"
  "“Stop glazing him, he's not that good.” = Yağ çekmeyi bırak, o kadar da iyi değil.\n\n"
  "Övgü yerindeyse “glazing” değil, sadece “hyping someone up” 😄 Sen en son kime yağ çektin?"),
 (482, '2026-12-21',
  "Bunu biliyor muydun? 📷\nCambridge'in 2026 yılın kelimesi kısa listesinde “analogue” da vardı: dijital teknoloji kullanmayan şey ya da etkinlik.\n\n"
  "Plak, film kamerası, kâğıt ajanda, telefonsuz bir akşam: hepsi “analogue”.\n\n“I'm getting into analogue hobbies: film photos and vinyl.”\n\n"
  "Senin en sevdiğin dijital olmayan hobi ne?"),
 (483, '2026-12-23',
  "Bunu biliyor muydun? 🎄\n“Xmas”taki X aslında bir İngilizce harf değil, Yunanca bir harf: Χ (chi). “Hristos”un Yunanca yazılışı Χριστός'un ilk harfi.\n\n"
  "Yani Xmas = Christmas. Okunuşu da çoğu zaman “Christmas”; “eks-mıs” diyen de var.\n\nYılbaşı tatilinde ne yapıyorsun?"),
 (484, '2026-12-25',
  "Bunu biliyor muydun? 🎁\nYarın, 26 Aralık, İngiltere'de “Boxing Day”. Boksla hiçbir ilgisi yok 😄\n\n"
  "Adının, eskiden Noel'in ertesi günü çalışanlara ve esnafa verilen hediye kutularından (Christmas box) geldiği söylenir. Bugün resmî tatil ve büyük indirim günü.\n\n"
  "“Are you going to the Boxing Day sales?”\n\nSen indirim günlerinde neye bakarsın?"),
 (485, '2026-12-27',
  "Bunu biliyor muydun? 🎬\nDictionary.com'un 2026 yılın kelimesi kısa listesinde “odyssey” vardı. Sebeplerinden biri: yazın vizyona giren “The Odyssey” filmi.\n\n"
  "“odyssey” = uzun, maceralı bir yolculuk. Kelime, Homeros'un Odysseus'un eve dönüşünü anlatan destanından geliyor.\n\n"
  "“Getting my visa was a real odyssey.” = Vize almak tam bir destandı.\n\nSenin 2026'daki “odyssey”in neydi?"),
]

# ---------- Metin gönderileri: n → (seri, konu, metin, ilk yorum) · ilk yorum None: yok, ... : olduğu gibi kalsın ----------
KEEP = ...
TEXTS = {
 # ===== 30 Kasım haftası: Work & Travel =====
 166: ('Günün Cümlesi', 'Work and Travel',
  "Work & Travel mülakatında ilk sorulardan biri: “What do you study?”\n\nÇoğumuz “3. sınıfım” derken “I'm in third class” diyoruz. İngilizcede “class” ders ya da sınıf grubu demek.\n\n"
  "👉 “I'm a third-year engineering student.” = Mühendislik 3. sınıf öğrencisiyim.\n👉 ABD'de: “I'm a junior.” (3. sınıf)\n\nSen kaçıncı sınıftasın, ne okuyorsun? İngilizce yaz 👇", None),
 169: ('Sesli Görev', 'Work and Travel',
  "Haftanın sesli görevi 🌊 Work & Travel haftası başladı.\n\nİşveren mülakatlarının zamanı. İlk soru çoğu zaman “Tell me about yourself.” Ezber paragraf yerine 3 cümlelik bir yol:\n\n"
  "Şimdi: “I'm a third-year tourism student.”\nGeçmiş: “Last summer, I worked at a café.”\nGelecek: “This summer, I want to work in a busy team.”\n\n"
  "Görev: Bu hafta her gün bu üç cümleyi kendi bilgilerinle sesli söyle. İlk cümleni yorumlara yaz, bakalım 👇", None),
 170: ('Günün Cümlesi', 'Work and Travel',
  "İşveren soruyor: “Why do you want this job?”\n\n“Because I want to travel” tek başına zayıf kalır; işveren önce bir çalışma arkadaşı arıyor 😄\n\n"
  "👉 “I enjoy working with people, and I'm not afraid of busy days.” = İnsanlarla çalışmayı seviyorum, yoğun günlerden korkmam.\n"
  "👉 “I want to use my English every day.” = İngilizcemi her gün kullanmak istiyorum.\n\nGezmek de bir sebep, ama cümlenin sonunda gelsin. Sen nasıl cevap verirdin?", None),
 172: ('Doğru mu Yanlış mı?', 'Work and Travel',
  "Mülakat başladı, heyecanlısın. İlk cümlen:\n“Sorry, my English is not very good.”\n\nİddia: Mülakata böyle başlamak iyi bir fikir.\n\n"
  "Doğru mu, yanlış mı? 🤔 Tahminini yaz, açıklaması ilk yorumda 👇",
  "Yanlış ❌ Özürle başlamak, daha ilk saniyede “zayıf noktama bak” demek.\n"
  "✅ Bunun yerine: “I'm still improving my English, so I might ask you to repeat something.” = İngilizcemi geliştiriyorum, bir şeyi tekrar etmenizi isteyebilirim.\n"
  "Hem dürüst hem özgüvenli. Soruyu anlamazsan: “Could you rephrase that?” = Başka şekilde sorar mısınız?"),
 173: ('Mini Diyalog', 'Work and Travel',
  "Work & Travel mülakatı, Zoom 💻\n\nİşveren: The job is mostly night shifts. Is that okay?\nEce: That works for me. I'm flexible.\n"
  "İşveren: Do you have any experience in food service?\nEce: Yes, I worked at a café in Kadıköy last summer.\n\n"
  "📝 “That works for me.” = Bana uyar.\n📝 “I'm flexible.” = Esneğim, saatler sorun değil.\n📝 “food service” = yiyecek-içecek hizmeti.", None),
 174: ('Günün Cümlesi', 'Work and Travel',
  "Work & Travel'da kafede çalışıyorsun. Müşteri: “Can I get a large iced latte with oat milk?” ☕\n\nHazır cevaplar:\n"
  "👉 “Coming right up!” = Hemen geliyor!\n👉 “Can I get a name for the order?” = Sipariş için isminizi alabilir miyim?\n"
  "👉 “For here or to go?” = Burada mı, paket mi?\n\nİngiltere'de son soru: “Eat in or take away?”",
  "Bu sefer müşteri sensin: LINGOOF'ta barista Goof soruyor, “Hey! What can I get for you?” Cevap senden ☕\n👉 {LINK}"),
 176: ('Gerçek Hayat Sahnesi', 'Work and Travel',
  "Otelde çalışıyorsun. Bir misafir resepsiyona geliyor, sinirli: “Excuse me, my room hasn't been cleaned!” 😤\n\nSakin kal, üç adım:\n"
  "👉 “I'm so sorry about that.” = Bunun için çok üzgünüm.\n👉 “Let me fix that right away.” = Hemen ilgileniyorum.\n"
  "👉 “I'll let my manager know.” = Müdürüme de haber vereceğim.\n\n“It's not my fault” ise kesinlikle yasak 😄 Sen olsan ne derdin?", None),
 180: ('Kelime Kutusu', 'Work and Travel',
  "Kelime kutusu 📦 Work & Travel ilanlarında göreceğin 5 iş:\n\n1. “lifeguard” = cankurtaran\n2. “server” = garson (ABD'de çok yaygın, cinsiyetsiz)\n"
  "3. “housekeeper” = kat görevlisi\n4. “line cook” = mutfakta hat aşçısı\n5. “ride operator” = lunaparkta oyuncak operatörü\n\nSen hangisinde çalışmak isterdin?", None),
 182: ('Günün Cümlesi', 'Work and Travel',
  "Mülakatta bir soruyu anlamadın. “What?” demek sert durur, “I don't understand” de konuşmayı kapatır.\n\n"
  "👉 “Sorry, could you rephrase that?” = Pardon, başka şekilde sorar mısınız?\n👉 “Do you mean…?” = …mı demek istiyorsunuz?\n\n"
  "İkincisi çok güçlü: anladığını kontrol ediyorsun, sohbet de devam ediyor.\n“Do you mean weekends or weekdays?”", None),
 186: ('Günün Cümlesi', 'Work and Travel',
  "Work & Travel işin bulundu, sıra konakta 🏠 İşverene sorulacak sorular:\n\n👉 “Do you offer housing?” = Konaklama sağlıyor musunuz?\n"
  "👉 “How much is the weekly rent?” = Haftalık kira ne kadar?\n👉 “Is it far from work?” = İşe uzak mı?\n\n"
  "Work & Travel'da kira bazen haftalık konuşulur, bazen maaştan kesilir. Sormak ayıp değil, sormamak pahalı 😄", None),
 190: ('Günün Cümlesi', 'Work and Travel',
  "Work & Travel'da ilk maaş günü yaklaşıyor 💵\n\n👉 “When's payday?” = Maaş günü ne zaman?\n"
  "👉 “We get paid every other Friday.” = İki haftada bir cuma maaş alıyoruz.\n👉 “Do we share tips?” = Bahşişler paylaşılıyor mu?\n\n"
  "“tips” = bahşiş, “paycheck” = maaş çeki. Sen ilk maaşınla ne yapardın?", None),
 # ===== 7 Aralık haftası: 2026'nın İngilizcesi =====
 194: ('Güncel İngilizce', 'İngilizce',
  "2026'nın İngilizcesi haftası başladı! Ders kitabında yok ama dizide, TikTok'ta, yabancı arkadaşının mesajında her gün var 📱\n\n"
  "İlki: “lowkey” = biraz, içten içe, belli etmeden\n“I'm lowkey excited about the trip.” = Gezi için içten içe heyecanlıyım.\n\n"
  "Tersi: “highkey” = açık açık\n“I highkey need a nap.” = Resmen kestirmeye ihtiyacım var.\n\nBu hafta neye lowkey heyecanlısın?", None),
 196: ('Goof Soruyor', 'İngilizce Konuşma',
  "Goof soruyor 🎙️ Bu kez 2026 usulü!\n\n“What's your toxic trait?”\nİnternette şakayla sorulan bir soru: “Kötü huyun ne?” Cevaplar da şakayla:\n\n"
  "“My toxic trait is thinking I can finish a series in one night.”\n= Kötü huyum, bir diziyi bir gecede bitirebileceğimi sanmak.\n\n"
  "İstersen şöyle başla: “My toxic trait is…” Cevabını yorumlara İngilizce yaz 👇",
  "Benimki 😄\n“My toxic trait is saying ‘one more episode’ at 2 a.m.”\n= Kötü huyum, gece ikide “bir bölüm daha” demek.\n\n"
  "Yüksek sesle denemek istersen Goof da LINGOOF'ta seni bekliyor, indirmesi ücretsiz 💜\n👉 {LINK}"),
 197: ('Sesli Görev', 'İngilizce Konuşma',
  "Haftanın sesli görevi 🙌 Onaylamanın 2026 hali\n\nArkadaşın bir şey söyledi, sen de katılıyorsun. “I agree” doğru ama ders kitabı gibi; gündelik konuşmada şunları duyarsın:\n\n"
  "“Facts!” = Kesinlikle, çok doğru!\n“Fr.” = for real, cidden\n“No cap.” = yalan yok, cidden\n\n"
  "Görev: Bu hafta her gün bir şeye sesli “Facts!” de 😄 Sen en çok hangisini duyuyorsun?", None),
 198: ('Güncel İngilizce', 'İngilizce',
  "“He's got rizz.” 😏\n\n“rizz” = karizma, özellikle flörtte insanı etkileme yeteneği. “charisma”dan kısaltılmış; Oxford 2023'te yılın kelimesi seçmişti.\n\n"
  "👉 “She has so much rizz.” = Çok karizmatik, insanı etkiliyor.\n👉 “He has no rizz.” = Hiç karizması yok 😄\n\nArkadaş grubunda en çok rizz'i olan kim?", None),
 200: ('Doğru mu Yanlış mı?', 'İngilizce',
  "Yeni çıkan filmi izledin, arkadaşın soruyor. Cevabın: “Honestly? It was mid.”\n\nİddia: “mid” burada “ortası güzeldi” demek.\n\n"
  "Doğru mu, yanlış mı? 🤔 Tahminini yaz, cevap ilk yorumda 👇",
  "Yanlış ❌ Ortasıyla ilgisi yok 😄\n✅ “mid” = vasat, idare eder, beklentiyi karşılamayan.\n“The food was mid.” = Yemek vasattı.\nÇok iyiyse: “It was fire!” ya da “That slaps!”"),
 201: ("Goof'un Günlüğü", 'İngilizce',
  "Goof'un günlüğü 💜 Uzungöl'de sisli bir sabah\n\nGöl kenarındaydım, sis dağlardan yavaş yavaş iniyordu. Yanımdaki turist telefonunu kaldırıp bağırdı: “This view is unreal!”\n\n"
  "“unreal” burada “gerçek değil” demek değil: “inanılmaz, bu kadar güzel olamaz”.\n\n"
  "Sonra ahşap bir evin önüne oturdum, elimde sıcak bir çay:\n“It's so peaceful here.” = Burası çok huzurlu.\n\nSenin “unreal” dediğin manzara neresi?", None),
 202: ('Güncel İngilizce', 'İngilizce',
  "Eskiden “spill the beans” (baklayı ağzından çıkarmak) derlerdi. Bugün daha çok şunu duyarsın:\n\n"
  "“Spill the tea!” ☕ = Anlat, dedikoduyu dök!\n“What's the tea?” = Ne var ne yok, dedikodu ne?\n\n"
  "“tea” burada çay değil; dedikodu, haber. Çay ülkesine çok yakışıyor 😄\n\nSen en son hangi dedikoduyu ilk duyan oldun?",
  "Bir de sesli söyle: “Okay, spill the tea!” LINGOOF'ta Goof'la konuşurken ekranda “Sıra sende · acele yok” yazar 💜\n👉 {LINK}"),
 204: ('Gerçek Hayat Sahnesi', 'İngilizce Konuşma',
  "Ev arkadaşın mutfakta garip bir tarif deniyor: makarnaya fıstık ezmesi 😳 Herkes itiraz ediyor.\n\nSen: “Let him cook!” = Bırakın yapsın, işini biliyor!\n\n"
  "Mutfak dışında da kullanılır: biri tuhaf ama belki dâhice bir şey yaparken “Let her cook!”\n\nSonuç kötü çıkarsa? “Okay, he shouldn't have cooked.” 😄", None),
 205: ('Akşam Notu', 'İngilizce',
  "Sabah 8 dersi var, gece 4'te yatmışsın 🥱 Arkadaşın “You okay?” diye soruyor.\n\n"
  "👉 “I'm running on four hours of sleep.” = 4 saatlik uykuyla ayaktayım.\n👉 “I'm running on coffee.” = Kahveyle ayakta duruyorum.\n\n"
  "“run on” = bir şeyle çalışmak, onunla ayakta kalmak. Araba benzinle çalışır, öğrenci kahveyle 😄\n\nSen bu hafta kaç saat uyudun?", None),
 206: ('Güncel İngilizce', 'İngilizce',
  "Arkadaşın yazdı: “Library at 8?”\nCevap tek kelime: “Bet.” 👍\n\n“bet” = tamam, anlaştık, olur. Bahisle ilgisi yok.\n\n"
  "👉 “Pizza tonight?” “Bet!”\nDaha resmî bir yerde: “Sounds good!”\n\nSen mesajlarda “tamam” için ne yazıyorsun: ok, k, bet?", None),
 208: ('Kelime Kutusu', 'İngilizce',
  "Kelime kutusu 📦 İnternetin 3 kelimesi\n\n1. “rage bait” = seni sinirlendirmek için yapılmış içerik. Oxford'un 2025 yılın kelimesi.\n“Don't reply, it's just rage bait.”\n\n"
  "2. “AI slop” = yapay zekâyla seri üretilmiş, özensiz içerik. “slop”, Merriam-Webster'ın 2025 kelimesiydi.\n“My feed is full of AI slop.”\n\n"
  "3. “doomscrolling” = kötü haberlerde durmadan kaydırmak.\n“Stop doomscrolling and go to sleep!”\n\nSenin akışında en çok hangisi var?", None),
 209: ('Akşam Notu', 'İngilizce',
  "İlk buluşma iyi gidiyordu. Sonra çorbayı şapırdatarak içti 😬\n\nİşte buna denir: “the ick” = ani soğuma, bir anda itici gelmek.\n"
  "“He chewed with his mouth open. Instant ick.” = Ağzı açık çiğnedi. Anında soğudum.\n\n“He gave me the ick.” = Beni soğuttu.\n\nSana en hızlı ick veren şey ne? 😄", None),
 210: ('Güncel İngilizce', 'İngilizce',
  "Finaller yaklaşıyor, sosyal hayat askıya alındı 📚\n\n2026 usulü: “I'm in my study era.” = Ders çalışma dönemimdeyim.\n\n"
  "“era” = dönem, devir. Son yıllarda her şey bir “era” oldu: “my gym era”, “my healthy era”, “my villain era” 😄\n\nSen şu an hangi era'dasın?", None),
 212: ('Cuma Modu', 'İş İngilizcesi',
  "Cuma modu 🎉 Saat altı, laptop kapanıyor.\n\nEkibe son mesaj: “Logging off for the weekend!” = Hafta sonu için çıkış yapıyorum!\n\n"
  "Tatile çıkıyorsan e-postana otomatik cevap: “I'm OOO until Monday.” (OOO = out of office, ofis dışındayım)\n\nBu hafta sonu plan ne: dışarı mı, kanepe mi?", None),
 213: ('Akşam Notu', 'İngilizce',
  "Bu hafta bolca 2026 İngilizcesi öğrendik, şimdi küçük bir uyarı ⚠️\n\nBunlar arkadaş arası. Mülakatta, hocana e-postada, iş toplantısında aynı şeyin düz hali:\n\n"
  "“I'm locked in.” → “I'm fully focused.”\n“No cap.” → “Honestly.”\n“It was mid.” → “It was okay, nothing special.”\n“Bet.” → “Sounds good.”\n\n"
  "Doğru İngilizce = doğru yerde doğru ton. Sen hangi ortamda en çok zorlanıyorsun?", None),
 214: ('Güncel İngilizce', 'İngilizce',
  "Arkadaşın küçük bir mesaj yüzünden yarım saattir dertleniyor. Sen:\n\n“It's not that deep.” = Abartma, o kadar önemli değil.\n\n"
  "Kelimesi kelimesine “o kadar derin değil”. Rahatlatmak için kullanılır ama tonuna dikkat: ciddi bir dertte söylersen kaba durur.\n\n"
  "Daha yumuşağı: “Don't overthink it.” = Fazla kafana takma.\n\nSen en son neyi fazla kafana taktın?", None),
 216: ('Bunu Biliyor muydun?', 'İngilizce',
  "Bunu biliyor muydun? ⚔️\n“slay” aslında çok eski ve korkutucu bir kelime: “öldürmek”. Masallarda ejderhalar “slay” edilir.\n\n"
  "Bugün Gen Z'de anlamı tamamen değişti: “harika yapmak, döktürmek”.\n“You slayed that presentation!” = Sunumda döktürdün!\n\n"
  "Bir kelime yüzyıllar içinde bu kadar değişebiliyor. Sen bu hafta neyi slay ettin?", None),
 217: ('Akşam Notu', 'İngilizce',
  "Uzun bir mesajın başında ya da sonunda: “TL;DR” 📝\n\nTL;DR = too long; didn't read (çok uzun, okumadım). Bugün daha çok “kısaca özet” anlamında:\n"
  "“TL;DR: The meeting moved to Friday.” = Kısacası: Toplantı cumaya kaydı.\n\nİş e-postasında da görürsün. Resmî hali: “In short,…” ya da “To sum up,…”\n\n"
  "Bu haftanın TL;DR'ı ne olurdu?", None),
 218: ('Güncel İngilizce', 'İngilizce',
  "Kasadaki adam her müşteriye aynı cümleyi, aynı tonla söylüyor. Gen Z buna diyor ki:\n\n“He's acting like an NPC.” 🤖\n\n"
  "NPC = non-player character, oyunlarda bilgisayarın yönettiği karakter. Bugün “robot gibi, kendi fikri yokmuş gibi davranan” demek.\n\n"
  "Tersi: “main character energy” = başrol enerjisi 😎\n\nSen bugün NPC miydin, main character mı?", None),
 220: ("Goof'un Pazar Hikâyesi", 'İngilizce',
  "Goof'un pazar hikâyesi 💜 Efes'ten\n\nMermer döşeli antik caddede yürüyordum, karşımda Celsus Kütüphanesi 🏛️ Gün batımı, sütunlar, hafif bir rüzgâr...\n\n"
  "Yanımdaki İngiliz turist sessizce şunu söyledi:\n“This is a core memory.”\n= Bu an hiç unutulmayacak anılarımdan biri.\n\n"
  "“core memory” = insanı insan yapan, unutulmaz anı. Bir animasyon filminden çıktı, şimdi herkesin dilinde.\n\nSenin 2026'daki core memory'n hangisi? 💜", None),
 221: ('Haftanın Özeti', 'İngilizce',
  "2026'nın İngilizcesi haftasının özeti 📱 7 ifade tek kartta.\n\nKaydet 🔖 Dizide, TikTok'ta, mesajda yakalayınca hatırla.\n\nHangisini ilk kullanacaksın? Numarasını yaz 💜", KEEP),
 # ===== 14 Aralık haftası: dizi ve internet (yalnızca eskiyen gönderi) =====
 244: ('Bunu Biliyor muydun?', 'İngilizce',
  "Bunu biliyor muydun? 🎬\nDizi altyazısında “SDH” ya da [door creaks], [sighs] gibi köşeli parantezler görüyorsan, bu işitme engelliler için hazırlanan altyazı: Subtitles for the Deaf and Hard of hearing.\n\n"
  "Bu altyazılar sesleri de yazıyor: [laughs] = gülüyor, [whispers] = fısıldıyor, [phone buzzing] = telefon titriyor.\n\n"
  "İngilizce öğrenirken çok işe yarar: konuşmanın yanında sesin kelimesini de öğrenirsin. Sen altyazıyı Türkçe mi açıyorsun, İngilizce mi?", None),
 # ===== 21 Aralık haftası: Erasmus =====
 250: ('Erasmus', 'Erasmus',
  "Erasmus 2027–28 başvuru dönemi birçok üniversitede kapıda. Bu hafta: başvurudan ilk haftaya Erasmus İngilizcesi ✈️\n\n"
  "İlk cümle, niyet mektubunun (motivation letter) açılışı:\n“I am applying for the Erasmus+ exchange programme because…”\n= Erasmus+ değişim programına başvuruyorum, çünkü…\n\n"
  "“because”tan sonra genel bir cümle değil, sana özel bir sebep yaz: bir ders, bir hoca, bir proje.\n\nSen hangi ülkeyi düşünüyorsun?", None),
 252: ('Goof Soruyor', 'Erasmus',
  "Goof soruyor 🎙️\n\n“If you could do Erasmus anywhere, where would you go?”\n= Erasmus'u istediğin yerde yapabilseydin nereye giderdin?\n\n"
  "Hayal sorusu, cevabı da hayal kalıbıyla: “I would go to… because…”\n“I'd go to Lisbon because I love the sea.”\n\nCevabını yorumlara İngilizce yaz 👇",
  "Benimki kolay 😄\n“I'd go to Vienna because I want to try every café there!”\n= Viyana'ya giderdim, çünkü oradaki her kafeyi denemek istiyorum!\n\n"
  "Cevabını bir de sesli söyle: LINGOOF'ta Goof'la konuştukça dilin alışır 💜 {LINK}"),
 253: ('Sesli Görev', 'Erasmus',
  "Haftanın sesli görevi ✈️ Erasmus sözlüsü için 1 dakika\n\nSorulabilecek ilk soru: “Why do you want to go on Erasmus?” Bir dakikalık cevap için üç parça:\n\n"
  "Sebep: “I want to study in an international environment.”\nÖrnek: “My department doesn't offer courses in urban design.”\nHedef: “I want to work abroad after I graduate.”\n\n"
  "Görev: Bu hafta her gün bu üç parçayı kendi bilgilerinle sesli söyle, telefona kaydet, dinle. İlk cümleni yorumlara yaz 👇", None),
 254: ('Erasmus', 'Erasmus',
  "Erasmus'a kabul geldi 🎉 Şimdi kâğıt işleri başlıyor. İlk duyacağın kelimeler:\n\n👉 “learning agreement” = öğrenim anlaşması (ders eşleştirme)\n"
  "👉 “ECTS credits” = AKTS kredisi\n👉 “course catalogue” = ders kataloğu\n👉 “transcript” = not dökümü\n\n"
  "“Has your learning agreement been signed?” = Öğrenim anlaşman imzalandı mı?\n\nEn çok hangi kâğıt işinden korkuyorsun?", None),
 256: ('Doğru mu Yanlış mı?', 'Erasmus',
  "Erasmus'tasın, hocana e-posta yazıyorsun:\n“Hello teacher, I want to change my course.”\n\nİddia: Bu e-posta yeterince kibar ve doğal.\n\n"
  "Doğru mu, yanlış mı? 🤔 Tahminini yaz, cevap ilk yorumda 👇",
  "Yanlış ❌ Bizdeki “Hocam” İngilizcede “teacher” olmuyor; üniversitede hocaya “teacher” diye seslenilmez.\n"
  "✅ “Dear Professor Smith, I'd like to ask about changing my course.”\n= Sayın Profesör Smith, ders değişikliği hakkında sormak istiyorum.\n"
  "Unvanı bilmiyorsan: “Dear Dr Smith” ya da “Dear Ms Smith”. “I want” yerine “I'd like” daha kibar."),
 257: ('Akşam Notu', 'Erasmus',
  "Erasmus'ta ders programında “office hours” yazıyor. Mesai saati değil 🙂\n\n“office hours” = hocanın, öğrencilerin soru sormak için ofisine gelebileceği saatler.\n"
  "👉 “Can I drop by during your office hours?” = Ofis saatlerinizde uğrayabilir miyim?\n\n"
  "Derste soramadığın soruyu burada sorarsın. Gitmek ayıp değil, bu saatler zaten öğrenciler için.\n\nSen hocana soru sormaya çekinir misin?", None),
 258: ('Erasmus', 'Erasmus',
  "Erasmus'ta oda bakıyorsun 🏠 Ev sahibine sorulacak 3 soru:\n\n👉 “Is it furnished?” = Eşyalı mı?\n👉 “Are bills included?” = Faturalar dâhil mi?\n"
  "👉 “How much is the deposit?” = Depozito ne kadar?\n\nABD'de faturalar için “utilities” denir: “Are utilities included?”\n\nErasmus'ta yurt mu, ev mi?", None),
 262: ('Erasmus', 'Erasmus',
  "Erasmus'ta ilk hafta. Sana bir “buddy” (gönüllü öğrenci rehberi) atanıyor:\n\n“My buddy showed me around campus.” = Buddy'm bana kampüsü gezdirdi.\n\n"
  "“show someone around” = birine bir yeri gezdirmek.\nSen de sorabilirsin: “Could you show me around?” = Bana etrafı gösterir misin?\n\nSen olsan ilk nereyi görmek isterdin?", None),
 264: ('Kelime Kutusu', 'Erasmus',
  "Kelime kutusu 📦 Erasmus'ta lazım olacak 3 okul kelimesi\n\n1. “semester” = dönem (İngiltere'de çoğu zaman “term”)\n“The spring semester starts in February.”\n\n"
  "2. “deadline” = son teslim tarihi\n“The deadline is Friday at noon.”\n\n3. “resit” = bütünleme (İngiltere) · ABD'de “retake”\n“I have to resit the exam in June.” = Haziranda bütünlemeye gireceğim.\n\n"
  "Sen hiç bütünlemeye kaldın mı? 😅", None),
 265: ('Akşam Notu', 'Erasmus',
  "Noel arifesi 🎄 Erasmus yurdunda herkes evine gidiyor. Duyacağın soru:\n\n“Are you going home for the holidays?” = Tatilde evine gidiyor musun?\n\n"
  "👉 “Yes, I'm flying back on Friday.” = Evet, cuma uçuyorum.\n👉 “No, I'm staying here. Want to hang out?” = Hayır, buradayım. Takılalım mı?\n\n"
  "Yurt dışında yılbaşını hiç tek geçirdin mi?", None),
 266: ('Günün Cümlesi', 'İngilizce',
  "Ofiste ya da yurtta Secret Santa çekilişi var 🎁 (Bizdeki yılbaşı çekilişi)\n\n👉 “Who did you get?” = Sana kim çıktı?\n👉 “It's a secret!” = Sır!\n"
  "👉 “The budget is 20 euros.” = Bütçe 20 euro.\n\nHediyeyi verirken: “Merry Christmas! I hope you like it.”\n\nSenin aldığın en iyi çekiliş hediyesi neydi?", None),
 268: ('Christmas', 'İngilizce', KEEP, "Bonus 🎄 İngiltere'de “Happy Christmas!” da çok duyulur."),
 269: ('Akşam Notu', 'Erasmus',
  "Erasmus'ta yeni tanıştığın biri ayrılırken: “We should hang out sometime!”\n\nPlan mı yaptınız? Henüz değil 😄 İngilizcede bu bazen sadece sıcak bir veda.\n\n"
  "Gerçek bir plan istiyorsan netleştir:\n👉 “Sure! Are you free on Saturday?” = Olur! Cumartesi boş musun?\n\n"
  "Sen “bir ara görüşelim” deyip hiç görüşmediğin kaç kişi var? 😅", None),
 270: ('Erasmus', 'Erasmus',
  "Tatilde Erasmus yurdu sessiz; aileni, arkadaşlarını, mantıyı özledin 🥟\n\n👉 “I'm so homesick.” = Memleketi çok özledim.\n"
  "👉 “I miss my mum's cooking.” = Annemin yemeklerini özledim.\n\n“homesick” tek kelimeyle bizim gurbet duygusu. Döndükten sonra Erasmus'u özlersen: “I miss my Erasmus life.”\n\n"
  "Sen en çok neyi özlerdin?", None),
 272: ('Bunu Biliyor muydun?', 'Erasmus',
  "Bunu biliyor muydun? 🎓\nABD'de üniversite öğrencisine çoğu zaman “Where do you go to school?” diye sorulur. “school” orada üniversiteyi de kapsıyor; “college” da günlük dilde üniversite demek.\n\n"
  "İngiltere'de ise “uni”: “What are you studying at uni?”\n\nYani ABD'de “I go to school in Boston” diyen biri lise öğrencisi olmayabilir 😄\n\n"
  "Sen “üniversite” derken hangisini kullanırsın: university, college, uni?", None),
 273: ('Akşam Notu', 'Erasmus',
  "Erasmus'ta “Turkish night” yaptınız; masada sarma, börek, baklava. Misafirler bakıyor, kimse elini uzatmıyor.\n\nBizim “Buyrun!” İngilizcede:\n"
  "👉 “Help yourself!” = Buyrun, alın, çekinmeyin!\n👉 “Dig in!” = Hadi başlayın!\n\nBiri tadınca soracak: “What's this called?” = Bunun adı ne?\n\n"
  "Sen yabancı arkadaşlarına hangi Türk yemeğini tattırırdın?", None),
 274: ('Erasmus', 'Erasmus',
  "Erasmus grubunda davet: “Potluck dinner on Saturday!” 🍲\n\n“potluck” = herkesin bir yemek getirdiği akşam yemeği.\n👉 “What should I bring?” = Ne getireyim?\n"
  "👉 “I'll bring dessert.” = Ben tatlı getiririm.\n\nDavette “BYO” görürsen: bring your own, kendininkini getir.\n\nSen potluck'a ne götürürdün?", None),
 277: ('Haftanın Özeti', 'Erasmus',
  "Erasmus haftasının özeti ✈️ Başvurudan ilk haftaya 7 cümle tek kartta.\n\nKaydet 🔖 Başvuru, ev arama ve ilk hafta için lazım.\n\nHangisi senin için en zoru? Numarasını yaz 💜", KEEP),
}

CARDS = {   # özet kartları: n → (görsel, açıklama)
 221: ('v3/th-guncel.jpg', "LINGOOF özet kartı, Goof 2.0 ile: 2026'nın İngilizcesi, 7 ifade: lowkey, Spill the tea, Let him cook, Bet, the ick, It's not that deep, NPC."),
 277: ('v3/th-erasmus.jpg', "LINGOOF özet kartı, Goof 2.0 ile: Erasmus İngilizcesi, 7 cümle: I am applying for… because…, learning agreement, Dear Professor Smith, office hours, Are bills included?, resit, Help yourself!"),
 289: ('v3/th-yil.jpg', "LINGOOF yılın özeti kartı, Goof 2.0 ile: 2026'nın 9 cümlesi: Could you say that again?, Tell me about yourself, I'll get back to you, Sorry, I was on mute, I'm down!, I'm good, thanks!, Knock on wood!, No spoilers!, Spill the tea!"),
}

# 31 Aralık 21:00 kapanış: yeni yıl videosu (g33)
CLOSING = (293, 'g33-vs-2027',
 "Ekimde “Merhaba, ben Goof!” diye başlamıştık. Yeni yıla üç saat kaldı 💜\n\n2027 hedefini Gen Z usulü söylemeye ne dersin?\n"
 "I will go to the gym. → Gym arc starts now.\nI will study more. → Locking in.\nI'll use my phone less. → Touching more grass.\n\n"
 "Burada okuyan, yazan, İngilizce cümle kurmayı deneyen herkese kocaman teşekkürler. Happy New Year! 2027'de görüşmek üzere!",
 "Goof'lu animasyon: 2027 hedefleri, eski usul ve Gen Z usulü.")

BANNED = ['I am agree', 'I have 25 years', 'I did a mistake', 'open the light', 'explain me', 'People is', 'discussed about',
          'depends of', 'raining cats and dogs', 'when pigs fly', 'piece of cake', 'Long time no see', 'cup of tea', 'Let it come easy',
          'Health to your hands', 'Let it be past', 'sympathetic', 'quick brown fox']


def find(n):
    return by_n[n]


def teaser(topic):
    end = '' if topic.endswith(('?', '!', '.')) else '.'
    return f"Yarın 13:00: {topic}{end} Her gün yeni bir Goof videosu; kaçırmamak için takip et 💜"


def main():
    changed = 0
    nexts = {d: short for (_, d, _, _, _, _, _, short, _) in REELS}
    nexts['2026-12-31'] = "Aralık'ın 5 altın cümlesi tek yerde"
    for (n, d, rid, topic, text, spoiler, cta, short, alt) in REELS:
        p = find(n)
        if str(n) in done:
            continue
        assert p['date'] == d and p['time'] == '13:00', (n, p['date'], p['time'])
        for k in ('spoiler', 'reply', 'img', 'carousel', 'alts', 'poll'):
            p.pop(k, None)
        p.update(series='Goof Videosu', topic=topic, text=text, video=f'medya:v3/{rid}.mp4', fallback_img=f'medya:v3/{rid}.jpg',
                 alt=alt, src=rid, cta=cta)
        if spoiler:
            p['spoiler'] = spoiler
        nxt = (date_add(d))
        if nxt in nexts:
            p['reply'] = teaser(nexts[nxt])
        changed += 1
    for (n, d, t, cid, topic, text, cta) in CAROUSELS:
        p = find(n)
        if str(n) in done:
            continue
        assert p['date'] == d and p['time'] == t, (n, p['date'], p['time'])
        for k in ('spoiler', 'img', 'video', 'fallback_img', 'alt', 'poll'):
            p.pop(k, None)
        keep_reply = p.get('reply') if p.get('series') == 'Haftanın Özeti' else None
        p.pop('reply', None)
        p.update(topic=topic, text=text, carousel=[f'medya:v3/{cid}/{j:02d}.jpg' for j in range(1, 11)],
                 alts=ig_alts.get(cid) or ALTS.get(cid, []), src=cid, cta=cta)
        if p.get('series') != 'Haftanın Özeti':
            p['series'] = 'Goof Kartları'
        if keep_reply:
            p['reply'] = keep_reply
        changed += 1
    for (n, d, text) in FACTS:
        p = find(n)
        if str(n) in done:
            continue
        assert p['date'] == d and p['time'] == '11:00', (n, p['date'])
        p.update(series='Bunu Biliyor muydun?', topic='İngilizce', text=text, reply=SERI)
        changed += 1
    for n, (series, topic, text, reply) in TEXTS.items():
        p = find(n)
        if str(n) in done:
            continue
        p['series'], p['topic'] = series, topic
        if text is not KEEP:
            p['text'] = text
        if reply is not KEEP:
            if reply:
                p['reply'] = reply
            else:
                p.pop('reply', None)
        for k in ('spoiler', 'poll'):
            p.pop(k, None)
        changed += 1
    for n, (img, alt) in CARDS.items():
        p = find(n)
        if str(n) not in done:
            p['img'], p['alt'] = img, alt
    n, rid, text, alt = CLOSING
    k = find(n)
    if str(n) not in done:
        k.update(text=text, video=f'medya:v3/{rid}.mp4', fallback_img=f'medya:v3/{rid}.jpg', alt=alt)

    # günde en fazla bir link: önce mevcut ilk yorum linkleri (saat sırasıyla), yoksa video/carousel çağrısı
    by_day = defaultdict(list)
    for p in posts:
        if str(p['n']) not in done and p['date'] >= START:
            by_day[p['date']].append(p)
    links = {}
    for d, items in sorted(by_day.items()):
        items.sort(key=lambda p: (p['time'], p['n']))
        has = [p for p in items if '{LINK}' in (p.get('reply') or '')]
        for p in has[1:]:
            p['reply'] = re.sub(r'\s*👉?\s*\{LINK\}', '', p['reply']).rstrip(' :\n')
        if has:
            links[d] = has[0]['n']
        else:
            cand = [p for p in items if p.get('cta') in CTA]
            if cand:
                p = cand[0]
                body = CTA[p['cta']]
                p['reply'] = (p['reply'] + '\n\n' + body) if p.get('reply') else body
                links[d] = p['n']
    for p in posts:
        if str(p['n']) not in done and p['date'] >= START:
            p.pop('cta', None)

    # klasik örnek denetimi (yaklaşan gönderilerde)
    bad = []
    for p in posts:
        if str(p['n']) in done or p['date'] < START:
            continue
        blob = ' '.join([p.get('text') or '', p.get('reply') or '', p.get('alt') or '', ' '.join(p.get('alts') or [])]).lower()
        for w in BANNED:
            if w.lower() in blob:
                bad.append((p['n'], w))
    (ROOT / 'posts.json').write_text(json.dumps(sorted(posts, key=lambda p: (p['date'], p['time'], p['n'])), ensure_ascii=False, indent=1) + '\n',
                                     encoding='utf-8')
    print(f'güncellenen gönderi: {changed} · link içeren gün: {len(links)}/{len(by_day)}')
    for d in sorted(by_day):
        print(d, 'link →', links.get(d, '-'))
    if bad:
        print('KLASİK ÖRNEK KALDI:', bad)
        sys.exit(1)


def date_add(d, days=1):
    from datetime import date, timedelta
    return (date.fromisoformat(d) + timedelta(days=days)).isoformat()


ALTS = {}   # yalnızca Threads'te olan carousel'ların görsel açıklamaları (Instagram'da yoksa)


def threads_only_alts():
    plan = Path('/home/claude/studio/plans/guncel.json')
    if not plan.exists():
        return
    for it in json.loads(plan.read_text(encoding='utf-8')):
        if it.get('kind') == 'carousel':
            plain = lambda s: re.sub(r'<[^>]+>', '', s).strip()
            ALTS[it['id']] = ([f"Kapak: {plain(it['hook'])}"] + [f"{x['en']} ({x['tr']})" for x in it['items']]
                              + [f"Mini test: {plain(it['quiz']['q'])}", f"Cevap: {it['quiz']['options'][it['quiz']['answer']]}"]
                              + ['Özet: ' + ' · '.join(x['en'] for x in it['items']), 'Kaydet, gönder, yorum yap'])


if __name__ == '__main__':
    threads_only_alts()
    main()
