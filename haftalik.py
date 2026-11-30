#!/usr/bin/env python3
"""Pazar döngüsü için haftalık veri özeti (API'ye gitmez; insights.json, posts.json ve state.json'u okur).

Thread'deki yöntem: "Her pazar en iyi 3 gönderini bul, neden tuttuğunu sor (kanca, biçim, konu), gelecek hafta
onlardan daha çok yap." Bu betik o kararın verisini tek yerde verir:
  - bu hafta ile önceki haftanın özeti (takipçi, takipçiye dönüşüm, hesap görüntülenmesi, medyan, yorum, tıklama)
  - kazananlar (en çok görülen ve en yüksek etkileşim oranlı 3 gönderi), en zayıf 3 gönderi
  - en çok görülen 3 yanıtımız (başkalarının gönderilerinde; kazanan yanıt gönderiye dönüşebilir)
  - son 14 günde kanca tipine, biçime, seriye ve saate göre tablolar
  - gelecek haftanın (pazartesi–pazar) planı ve uyarılar (kanca yok, link, video, zincir)
  - kurallardan çıkan öneriler (video kuralı, en zayıf seriler)

Kullanım:
  python3 haftalik.py                 # Markdown özet
  python3 haftalik.py --json          # aynı veri JSON olarak
  python3 haftalik.py --tarih 2026-12-06   # o günün akşamında çalışmış gibi
Yalnızca Python standart kütüphanesi kullanılır.
"""
import json
import sys
from datetime import date, datetime, time, timedelta

from bot import TZ, has_link, load, media_kind, slot_time
from insights import build_rows, clicks_by_post, median
from kanca import hook_of, ilk_satir, seri_etiketi_mi

MIN_VIEWS_FOR_RATE = 20       # etkileşim oranı sıralamasında en az bu kadar görüntülenme
VIDEO_MIN_POSTS = 5           # video kuralı en az bu kadar videoyla karar verir
VIDEO_WEEKLY_CAP = 4          # video metnin altında kalırsa haftalık üst sınır


def _now():
    if '--tarih' in sys.argv:
        d = date.fromisoformat(sys.argv[sys.argv.index('--tarih') + 1])
        return datetime.combine(d, time(17, 0), tzinfo=TZ)
    return datetime.now(TZ)


def _count_on(followers, day):
    """O gün ya da öncesindeki en son takipçi sayısı."""
    best = None
    for f in followers:
        if f['date'] <= day.isoformat():
            best = f['count']
    return best


def _sum_days(daily, start, end):
    return sum(v for d, v in daily.items() if start.isoformat() < d <= end.isoformat())


def _rate(rs):
    v = sum(r['views'] for r in rs)
    return round(100 * sum(r['eng'] for r in rs) / v, 1) if v else None


def _group(rows, key):
    out = {}
    for r in rows:
        out.setdefault(r[key], []).append(r)
    res = []
    for k, rs in out.items():
        res.append({'ad': k, 'gonderi': len(rs), 'ort': round(sum(r['views'] for r in rs) / len(rs)),
                    'medyan': median([r['views'] for r in rs]), 'begeni': round(sum(r['likes'] for r in rs) / len(rs), 1),
                    'yorum': round(sum(r['replies'] for r in rs) / len(rs), 2), 'oran': _rate(rs)})
    return sorted(res, key=lambda x: -x['medyan'])


def _post_row(r):
    return {'n': r['n'], 'tarih': f'{r["date"]} {r["time"]}', 'seri': r['series'], 'bicim': r['kind'], 'kanca': r['hook'],
            'goruntulenme': r['views'], 'begeni': r['likes'], 'yorum': r['replies'], 'paylasim': r['shares'],
            'oran': _rate([r]), 'ilk_satir': r['start']}


def collect(now):
    data = load('insights.json', {'posts': {}, 'followers': []})
    state = load('state.json', {'posted': {}, 'skipped': []})
    plan = load('posts.json')
    posts = {str(p['n']): p for p in plan}
    rows = build_rows(data, state, posts)
    fetched = max((v.get('fetched', '') for v in data['posts'].values()), default='')

    end = now - timedelta(hours=24)                       # son 24 saattekiler henüz oturmadı
    cur = [r for r in rows if end - timedelta(days=7) < r['when'] <= end]
    prev = [r for r in rows if end - timedelta(days=14) < r['when'] <= end - timedelta(days=7)]
    last14 = [r for r in rows if end - timedelta(days=14) < r['when'] <= end]

    today = now.date()
    fol = data.get('followers') or []
    f_now, f_7, f_14 = _count_on(fol, today), _count_on(fol, today - timedelta(days=7)), _count_on(fol, today - timedelta(days=14))
    pv = data.get('profile_views') or {}
    views_cur = _sum_days(pv, today - timedelta(days=7), today)
    views_prev = _sum_days(pv, today - timedelta(days=14), today - timedelta(days=7))
    gain_cur = f_now - f_7 if f_now is not None and f_7 is not None else None
    gain_prev = f_7 - f_14 if f_7 is not None and f_14 is not None else None

    rep = data.get('replies_out') or {}
    ref = datetime.fromisoformat(fetched).astimezone(TZ) if fetched else now   # insights.md ile aynı pencere
    rep_cur = [v for v in rep.values() if v['at'] >= (ref - timedelta(days=7)).isoformat()[:16]]
    clicks = (data.get('clicks') or {}).get('daily') or []
    def clicks_between(a, b):
        xs = [c for c in clicks if a.isoformat() <= c['date'] <= b.isoformat()]
        return xs[-1]['sum'] - xs[0]['sum'] if len(xs) >= 2 else None

    summary = {
        'takipci': f_now, 'yeni_takipci': gain_cur, 'yeni_takipci_onceki': gain_prev,
        'hesap_goruntulenme': views_cur, 'hesap_goruntulenme_onceki': views_prev,
        'donusum_binde': round(1000 * gain_cur / views_cur, 2) if gain_cur is not None and views_cur else None,
        'donusum_binde_onceki': round(1000 * gain_prev / views_prev, 2) if gain_prev is not None and views_prev else None,
        'gonderi': len(cur), 'gonderi_onceki': len(prev),
        'medyan': median([r['views'] for r in cur]), 'medyan_onceki': median([r['views'] for r in prev]),
        'yorum_gonderi_basi': round(sum(r['replies'] for r in cur) / len(cur), 2) if cur else None,
        'yanit_sayisi': len(rep_cur), 'yanit_goruntulenme': sum(v['views'] for v in rep_cur),
        'tiklama_7g': clicks_between(today - timedelta(days=7), today),
    }

    by_views = sorted(cur, key=lambda r: -r['views'])
    rated = [r for r in cur if r['views'] >= MIN_VIEWS_FOR_RATE]
    winners = {
        'en_cok_gorulen': [_post_row(r) for r in by_views[:3]],
        'en_yuksek_oran': [_post_row(r) for r in sorted(rated, key=lambda r: -(_rate([r]) or 0))[:3]],
        'en_zayif': [_post_row(r) for r in sorted(cur, key=lambda r: (r['views'], r['eng']))[:3]],
        'yanitlar': [{'tarih': v['at'][:16].replace('T', ' '), 'goruntulenme': v['views'], 'begeni': v['likes'],
                      'cevap': v['replies'], 'baslangic': v['start'], 'link': v['link']}
                     for v in sorted(rep_cur, key=lambda v: -v['views'])[:3]],
    }

    tables = {k: _group(last14, key) for k, key in (('kanca', 'hook'), ('bicim', 'kind'), ('seri', 'series'), ('saat', 'time'))}

    # gelecek hafta: pazartesi–pazar
    start = today + timedelta(days=(7 - today.weekday()) % 7 or 7)
    days = [start + timedelta(days=i) for i in range(7)]
    done = set(state['posted']) | {str(n) for n in state['skipped']}
    nxt = []
    for p in plan:
        if p['date'] not in {d.isoformat() for d in days} or str(p['n']) in done:
            continue
        flags = []
        if seri_etiketi_mi(p):
            flags.append('kanca yok')
        if not p.get('hook_tipi'):
            flags.append('hook_tipi yok')
        if has_link(p):
            flags.append('link')
        if p.get('chain'):
            flags.append(f'zincir {len(p["chain"]) + 1} parça')
        nxt.append({'n': p['n'], 'tarih': p['date'], 'saat': p['time'], 'seri': p['series'], 'bicim': media_kind(p),
                    'kanca': hook_of(p), 'ilk_satir': ilk_satir(p['text'])[:70], 'uyari': flags})

    # kurallar
    rules = []
    vids = [r for r in last14 if r['kind'] == 'video']
    texts = [r for r in last14 if r['kind'] == 'metin']
    if len(vids) >= VIDEO_MIN_POSTS and texts:
        mv, mt = median([r['views'] for r in vids]), median([r['views'] for r in texts])
        lv = sum(r['likes'] for r in vids) / len(vids)
        lt = sum(r['likes'] for r in texts) / len(texts)
        if mv < mt and lv <= lt:
            n_next = sum(1 for x in nxt if x['bicim'] == 'video')
            rules.append(f'VİDEO KURALI: son 14 günde {len(vids)} video, medyan {mv:.0f} (metin {mt:.0f}), ort. beğeni '
                         f'{lv:.1f} (metin {lt:.1f}). Gelecek hafta video en fazla {VIDEO_WEEKLY_CAP} olmalı '
                         f'(planda {n_next}); boşalan 13:00 saatlerine en iyi giden seriler.')
        else:
            rules.append(f'Video kuralı: {len(vids)} video, medyan {mv:.0f} (metin {mt:.0f}); videolar kalabilir.')
    elif vids:
        rules.append(f'Video kuralı: son 14 günde yalnızca {len(vids)} video var, karar için en az {VIDEO_MIN_POSTS} gerekli.')
    weak = [s for s in tables['seri'] if s['gonderi'] >= 3][-3:]
    if weak:
        rules.append('En zayıf seriler (son 14 gün, en az 3 gönderi, medyana göre): ' +
                     ', '.join(f'{s["ad"]} (medyan {s["medyan"]:.0f})' for s in reversed(weak)))
    chains = [r for r in last14 if r['kind'] == 'zincir']
    if chains:
        rules.append(f'Zincir: son 14 günde {len(chains)} zincir, medyan {median([r["views"] for r in chains]):.0f} '
                     f'(metin {median([r["views"] for r in texts]):.0f}).' if texts else '')
    label_next = [x for x in nxt if 'kanca yok' in x['uyari'] or 'hook_tipi yok' in x['uyari']]
    if label_next:
        rules.append(f'Gelecek haftada {len(label_next)} gönderinin kancası eksik: ' +
                     ', '.join(f'#{x["n"]}' for x in label_next))
    link_src = sorted(clicks_by_post(data).items(), key=lambda kv: -kv[1])

    return {'tarih': now.isoformat(timespec='minutes'), 'veri_tarihi': fetched, 'ozet': summary, 'kazananlar': winners,
            'tablolar': tables, 'gelecek_hafta': {'baslangic': start.isoformat(), 'bitis': days[-1].isoformat(), 'gonderiler': nxt},
            'kurallar': [r for r in rules if r], 'link_kaynaklari': link_src}


def _fmt(x, nd=0):
    if x is None:
        return '–'
    if isinstance(x, float):
        return f'{x:.{nd}f}'
    return str(x)


def to_markdown(d):
    s = d['ozet']
    out = [f'# Haftalık döngü verisi · {d["tarih"][:10]}', '',
           f'Veri: insights.json, son güncelleme {d["veri_tarihi"][:16].replace("T", " ")}. Hafta = son 24 saat hariç son 7 gün.', '',
           '## Özet', '', '| Ölçü | Bu hafta | Önceki hafta |', '|---|---:|---:|',
           f'| Takipçi (bugün) | {_fmt(s["takipci"])} | |',
           f'| Yeni takipçi | {_fmt(s["yeni_takipci"])} | {_fmt(s["yeni_takipci_onceki"])} |',
           f'| Hesap görüntülenmesi | {_fmt(s["hesap_goruntulenme"])} | {_fmt(s["hesap_goruntulenme_onceki"])} |',
           f'| Takipçiye dönüşüm (yeni takipçi / 1.000 görüntülenme) | {_fmt(s["donusum_binde"], 2)} | {_fmt(s["donusum_binde_onceki"], 2)} |',
           f'| Gönderi | {s["gonderi"]} | {s["gonderi_onceki"]} |',
           f'| Gönderi başına medyan görüntülenme | {_fmt(s["medyan"])} | {_fmt(s["medyan_onceki"])} |',
           f'| Gönderi başına yorum (başkalarından) | {_fmt(s["yorum_gonderi_basi"], 2)} | |',
           f'| Yanıtlarımız (adet / görüntülenme) | {s["yanit_sayisi"]} / {s["yanit_goruntulenme"]} | |',
           f'| App Store tıklaması (7 gün) | {_fmt(s["tiklama_7g"])} | |', '']

    def posts_table(title, rows):
        lines = [f'## {title}', '', '| # | Tarih | Seri | Biçim | Kanca | Görüntülenme | Beğeni | Yorum | Oran | İlk satır |',
                 '|---:|---|---|---|---|---:|---:|---:|---:|---|']
        for r in rows:
            lines.append(f'| {r["n"]} | {r["tarih"]} | {r["seri"]} | {r["bicim"]} | {r["kanca"]} | {r["goruntulenme"]} | '
                         f'{r["begeni"]} | {r["yorum"]} | %{_fmt(r["oran"], 1)} | {r["ilk_satir"]} |')
        return lines + ['']

    w = d['kazananlar']
    out += posts_table('Kazananlar: en çok görülen 3 gönderi', w['en_cok_gorulen'])
    out += posts_table(f'Kazananlar: en yüksek etkileşim oranı (en az {MIN_VIEWS_FOR_RATE} görüntülenme)', w['en_yuksek_oran'])
    out += posts_table('En zayıf 3 gönderi', w['en_zayif'])
    out += ['## En çok görülen 3 yanıtımız', '', '| Tarih | Görüntülenme | Beğeni | Cevap | Başlangıç |', '|---|---:|---:|---:|---|']
    for v in w['yanitlar']:
        out.append(f'| {v["tarih"]} | {v["goruntulenme"]} | {v["begeni"]} | {v["cevap"]} | [{v["baslangic"][:45]}]({v["link"]}) |')
    out.append('')
    names = {'kanca': 'Kanca tipine göre', 'bicim': 'Biçime göre', 'seri': 'Seriye göre', 'saat': 'Saate göre'}
    for key, title in names.items():
        out += [f'## {title} (son 14 gün, medyana göre)', '', '| | Gönderi | Ort. | Medyan | Beğeni | Yorum | Oran |',
                '|---|---:|---:|---:|---:|---:|---:|']
        for g in d['tablolar'][key]:
            out.append(f'| {g["ad"]} | {g["gonderi"]} | {g["ort"]} | {g["medyan"]:.0f} | {g["begeni"]} | {g["yorum"]} | %{_fmt(g["oran"], 1)} |')
        out.append('')
    out += ['## Link tıklamaları (kaynak başına, planın başından beri)', '']
    out += [f'- {k}: {v}' for k, v in d['link_kaynaklari']] + ['']
    g = d['gelecek_hafta']
    out += [f'## Gelecek hafta ({g["baslangic"]} – {g["bitis"]})', '',
            '| # | Tarih | Saat | Seri | Biçim | Kanca | Uyarı | İlk satır |', '|---:|---|---|---|---|---|---|---|']
    for x in g['gonderiler']:
        out.append(f'| {x["n"]} | {x["tarih"]} | {x["saat"]} | {x["seri"]} | {x["bicim"]} | {x["kanca"]} | '
                   f'{", ".join(x["uyari"])} | {x["ilk_satir"]} |')
    out += ['', '## Kurallardan çıkanlar', ''] + [f'- {r}' for r in d['kurallar']] + ['']
    return '\n'.join(out)


if __name__ == '__main__':
    result = collect(_now())
    if '--json' in sys.argv:
        print(json.dumps(result, ensure_ascii=False, indent=1, default=str))
    else:
        print(to_markdown(result))
