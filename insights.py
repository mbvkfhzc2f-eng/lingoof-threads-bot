#!/usr/bin/env python3
"""LINGOOF Threads istatistikleri.

Paylaşılan her gönderinin görüntülenme, beğeni, yorum, repost, alıntı ve paylaşım sayılarını Threads API'den çeker;
takipçi sayısını, profil görüntülenmelerini ve link tıklamalarını (App Store linki) günlük kaydeder. insights.json'a ham
veriyi, insights.md'ye seri, biçim (metin, görsel, video, carousel...), gün ve saat bazında özet raporu yazar. Böylece
neyin erişim, sohbet ve indirme getirdiği görülür ve plan buna göre ayarlanır.

Token'da `threads_manage_insights` izni yoksa hata vermez, uyarı yazıp çıkar (paylaşımlar etkilenmez).
Yalnızca Python standart kütüphanesi kullanılır.
"""
import os
import sys
from datetime import date, datetime, timedelta
from urllib.parse import parse_qs, urlparse

from bot import ROOT, TZ, api, load, media_kind, save, slot_time
from kanca import hook_of

METRICS = ['views', 'likes', 'replies', 'reposts', 'quotes', 'shares']
ENGAGE = METRICS[1:]
PLAN_START = datetime(2026, 10, 18, tzinfo=TZ)
DAYS = ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar']


def value(item):
    if 'total_value' in item:
        return item['total_value'].get('value', 0)
    vals = item.get('values') or [{}]
    return vals[-1].get('value', 0)


def fetch(token, media_id):
    data = api('GET', f'{media_id}/insights', {'metric': ','.join(METRICS)}, token).get('data', [])
    got = {d['name']: value(d) for d in data}
    return {m: int(got.get(m, 0) or 0) for m in METRICS}


def warn(msg):
    print(f'::warning title=İstatistikler alınamadı::{msg}')
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary, 'a', encoding='utf-8') as f:
            f.write(f'### İstatistikler alınamadı\n\n{msg}\n')


def rate(rows):
    views = sum(r['views'] for r in rows)
    eng = sum(r['eng'] for r in rows)
    return f'%{100 * eng / views:.1f}' if views else '–'


def median(xs):
    xs = sorted(xs)
    if not xs:
        return 0
    m = len(xs) // 2
    return xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2


def table(groups, label, order=None):
    lines = [f'| {label} | Gönderi | Ort. görüntülenme | Medyan | Ort. beğeni | Ort. yorum | Etkileşim oranı |',
             '|---|---:|---:|---:|---:|---:|---:|']
    items = list(groups.items())
    if order:
        items.sort(key=lambda kv: order.index(kv[0]) if kv[0] in order else 99)
    else:
        items.sort(key=lambda kv: -sum(r['eng'] for r in kv[1]) / len(kv[1]))
    for name, rows in items:
        n = len(rows)
        lines.append(f'| {name} | {n} | {sum(r["views"] for r in rows) / n:.0f} | {median([r["views"] for r in rows]):.0f}'
                     f' | {sum(r["likes"] for r in rows) / n:.1f} | {sum(r["replies"] for r in rows) / n:.1f} | {rate(rows)} |')
    return '\n'.join(lines)


def week_compare(rows, followers, now):
    """Son 7 gün ile önceki 7 günü karşılaştırır (son 24 saatteki gönderiler henüz oturmadığı için hariç)."""
    end = now - timedelta(hours=24)
    cur = [r for r in rows if end - timedelta(days=7) < r['when'] <= end]
    prev = [r for r in rows if end - timedelta(days=14) < r['when'] <= end - timedelta(days=7)]

    def stats(rs):
        if not rs:
            return '–', '–', '–'
        return f'{sum(r["views"] for r in rs) / len(rs):.0f}', f'{median([r["views"] for r in rs]):.0f}', f'{sum(r["replies"] for r in rs) / len(rs):.2f}'

    fol = {f['date']: f['count'] for f in followers}
    def gain(a, b):
        x, y = fol.get(a.isoformat()), fol.get(b.isoformat())
        return f'{y - x:+d}' if x is not None and y is not None else '–'
    today = now.date()
    c, p = stats(cur), stats(prev)
    return '\n'.join([
        '| Dönem | Gönderi | Ort. görüntülenme | Medyan | Ort. yorum | Yeni takipçi |', '|---|---:|---:|---:|---:|---:|',
        f'| Son 7 gün | {len(cur)} | {c[0]} | {c[1]} | {c[2]} | {gain(today - timedelta(days=7), today)} |',
        f'| Önceki 7 gün | {len(prev)} | {p[0]} | {p[1]} | {p[2]} | {gain(today - timedelta(days=14), today - timedelta(days=7))} |'])


def clicks_section(data, rows):
    c = data.get('clicks') or {}
    total = c.get('total') or {}
    if not total and not c.get('error'):
        return []
    out = ['## Link tıklamaları (App Store)', '']
    if c.get('error'):
        return out + [f'Alınamadı: {c["error"]}', '']
    daily = c.get('daily') or []
    week = ''
    if len(daily) >= 2:
        ref = daily[max(0, len(daily) - 8)]
        days = (date.fromisoformat(daily[-1]['date']) - date.fromisoformat(ref['date'])).days
        week = f' · son {days} günde **{daily[-1]["sum"] - ref["sum"]}**' if days else ''
    out.append(f'Planın başından beri **{sum(total.values())}** tıklama{week}. Linkler gönderi numarasıyla işaretli '
               '(`?ct=th-<no>`, profil linki `th-bio`), böylece tıklamanın nereden geldiği görülüyor.')
    by = clicks_by_post(data)
    info = {str(r['n']): r for r in rows}
    out += ['', '| Kaynak | Tıklama | Gönderi | Biçim | Görüntülenme |', '|---|---:|---|---|---:|']
    for key, v in sorted(by.items(), key=lambda kv: -kv[1]):
        r = info.get(key)
        name = {'bio': 'Profil linki'}.get(key, f'#{key}' if key.isdigit() else key)
        out.append(f'| {name} | {v} | {(r["start"] if r else "")[:36]} | {r["kind"] if r else ""} | {r["views"] if r else ""} |')
    out.append('')
    return out


def profile_views_section(data, rows, now):
    pv = data.get('profile_views') or {}
    if not pv:
        return []
    days = sorted(pv.items())
    last7 = sum(v for d, v in days[-7:])
    prev7 = sum(v for d, v in days[-14:-7])
    start = (now - timedelta(days=7)).date().isoformat()
    own = sum(r['views'] for r in rows if r['date'] >= start)
    rep = sum(v['views'] for v in (data.get('replies_out') or {}).values() if v['at'][:10] >= start)
    share = f' · yanıtların payı %{100 * rep / (own + rep):.0f}' if own + rep else ''
    return ['## Hesap görüntülenmeleri', '',
            f'Son 7 gün: **{last7}** · önceki 7 gün: {prev7}', '',
            f'Aynı 7 günde kendi gönderilerimiz {own}, başkalarının gönderilerine yazdığımız yanıtlar {rep} görüntülenme aldı{share}. '
            "Hesap düzeyi `views` metriği yaklaşık bu ikisinin toplamı: büyümenin motoru yanıtlar.", '']


def post_of_link(url):
    """'...?ct=th-400' → '400'; 'th-bio' → 'bio'; takipsiz link → None."""
    ct = (parse_qs(urlparse(url).query).get('ct') or [''])[0]
    return ct[3:] if ct.startswith('th-') else None


def clicks_by_post(data):
    out = {}
    for url, v in ((data.get('clicks') or {}).get('total') or {}).items():
        key = post_of_link(url) or 'takipsiz (eski link)'
        out[key] = out.get(key, 0) + v
    return out


def replies_metrics(token, data, state, now):
    """Başkalarının gönderilerine yazdığımız yanıtların (yanıt görevi) görüntülenme ve beğenileri, son 8 gün."""
    ours = {v['id'] for v in state['posted'].values()} | {v.get('reply_id') for v in state['posted'].values() if v.get('reply_id')}
    since = now - timedelta(days=8)
    store = {k: v for k, v in (data.get('replies_out') or {}).items() if v.get('at', '') >= since.isoformat()[:10]}
    params = {'fields': 'id,timestamp,permalink,text,root_post', 'limit': 100}
    pages = 0
    try:
        while pages < 6:
            res = api('GET', 'me/replies', params, token)
            items = res.get('data', [])
            pages += 1
            stop = False
            for r in items:
                ts = datetime.strptime(r['timestamp'], '%Y-%m-%dT%H:%M:%S%z').astimezone(TZ)
                if ts < since:
                    stop = True
                    break
                if (r.get('root_post') or {}).get('id') in ours:
                    continue                            # kendi gönderimizin altındaki yanıtlar ayrı
                try:
                    m = api('GET', f'{r["id"]}/insights', {'metric': 'views,likes,replies'}, token).get('data', [])
                    got = {d['name']: int(value(d) or 0) for d in m}
                except RuntimeError:
                    got = store.get(r['id'], {})
                store[r['id']] = {'at': ts.isoformat(timespec='minutes'), 'views': got.get('views', 0), 'likes': got.get('likes', 0),
                                  'replies': got.get('replies', 0), 'link': r.get('permalink', ''), 'start': (r.get('text') or '')[:60]}
            after = (res.get('paging') or {}).get('cursors', {}).get('after')
            if stop or not after or not items:
                break
            params = dict(params, after=after)
        data['replies_out'] = store
        print(f'Yanıtlarımız: son 8 günde {len(store)} yanıt, {sum(v["views"] for v in store.values())} görüntülenme')
    except RuntimeError as e:
        print(f'Yanıtlarımız okunamadı: {e}')


def replies_section(data, now):
    store = data.get('replies_out') or {}
    if not store:
        return []
    start = (now - timedelta(days=7)).isoformat()[:16]
    rs = [v for v in store.values() if v['at'] >= start]
    if not rs:
        return []
    views = [v['views'] for v in rs]
    out = ['## Yanıtlarımızın erişimi (son 7 gün)', '',
           f'Başkalarının gönderilerine **{len(rs)}** yanıt · toplam **{sum(views)}** görüntülenme · medyan {median(views):.0f} · '
           f'{sum(v["likes"] for v in rs)} beğeni · {sum(v["replies"] for v in rs)} cevap', '',
           '| Tarih | Görüntülenme | Beğeni | Cevap | Başlangıç |', '|---|---:|---:|---:|---|']
    for v in sorted(rs, key=lambda v: -v['views'])[:8]:
        out.append(f'| {v["at"][:16].replace("T", " ")} | {v["views"]} | {v["likes"]} | {v["replies"]} | '
                   f'[{v["start"][:40].replace("|", "/")}]({v["link"]}) |')
    out.append('')
    return out


def report(rows, data, now):
    followers = data['followers']
    by_series, by_time, by_kind, by_day = {}, {}, {}, {}
    for r in rows:
        by_series.setdefault(r['series'], []).append(r)
        by_time.setdefault(r['time'], []).append(r)
        by_kind.setdefault(r['kind'], []).append(r)
        by_day.setdefault(DAYS[r['when'].weekday()], []).append(r)
    total_views = sum(r['views'] for r in rows)
    out = ['# LINGOOF Threads istatistikleri',
           f'Son güncelleme: {now:%d.%m.%Y %H:%M} (Türkiye saati) · {len(rows)} gönderi · '
           f'toplam {total_views:,} görüntülenme · etkileşim oranı {rate(rows)}'.replace(',', '.')]
    if followers:
        first, last = followers[0], followers[-1]
        out.append(f'Takipçi: **{last["count"]}** ({first["date"]} tarihinden beri {last["count"] - first["count"]:+d})')
    out += ['', 'Etkileşim = beğeni + yorum + repost + alıntı + paylaşım. Oran = etkileşim / görüntülenme. '
            'Yorum sayısına botun kendi ilk yorumu dahil değil. Son 24 saatte paylaşılanlar henüz oturmadığı için düşük görünebilir.',
            '', '## Son 7 gün', '', week_compare(rows, followers, now), '']
    out += clicks_section(data, rows)
    out += replies_section(data, now)
    out += profile_views_section(data, rows, now)
    by_hook, by_hook_recent = {}, {}
    recent = now - timedelta(days=14)
    for r in rows:
        by_hook.setdefault(r['hook'], []).append(r)
        if r['when'] >= recent:
            by_hook_recent.setdefault(r['hook'], []).append(r)
    out += ['## Kanca tipine göre', '',
            'İlk satırın tipi (`hook_tipi`, HOOKLAR.md). 1 Aralık öncesi gönderilerde tip ilk satırdan tahmin edildi; '
            '"etiket" = yalnızca seri adıyla açılan eski düzen.', '',
            '**Son 14 gün**', '', table(by_hook_recent, 'Kanca') if by_hook_recent else '–', '',
            '**Tümü**', '', table(by_hook, 'Kanca'), '']
    out += ['## Biçime göre', '', table(by_kind, 'Biçim'), '',
            '## Seriye göre', '', table(by_series, 'Seri'), '',
            '## Saate göre', '', table(by_time, 'Saat'), '',
            '## Güne göre', '', table(by_day, 'Gün', DAYS), '',
            '## En çok görülen 10 gönderi', '', '| # | Tarih | Seri | Biçim | Görüntülenme | Beğeni | Yorum | Başlangıç |',
            '|---:|---|---|---|---:|---:|---:|---|']
    for r in sorted(rows, key=lambda r: -r['views'])[:10]:
        out.append(f'| {r["n"]} | {r["date"]} {r["time"]} | {r["series"]} | {r["kind"]} | {r["views"]} | {r["likes"]} | {r["replies"]}'
                   f' | {r["start"]} |')
    out += ['', '## En çok yorum alan 10 gönderi', '', '| # | Tarih | Seri | Biçim | Yorum | Görüntülenme | Başlangıç |',
            '|---:|---|---|---|---:|---:|---|']
    for r in sorted(rows, key=lambda r: (-r['replies'], -r['views']))[:10]:
        out.append(f'| {r["n"]} | {r["date"]} {r["time"]} | {r["series"]} | {r["kind"]} | {r["replies"]} | {r["views"]} | {r["start"]} |')
    return '\n'.join(out) + '\n'


def user_metrics(token, data, now):
    """Link tıklamaları (planın başından beri, link başına) ve son 30 günün günlük profil görüntülenmeleri."""
    since, until = int(PLAN_START.timestamp()), int(now.timestamp())
    try:
        res = api('GET', 'me/threads_insights', {'metric': 'clicks', 'since': since, 'until': until}, token).get('data', [])
        total = {}
        for item in res:
            for lv in item.get('link_total_values') or []:
                total[lv.get('link_url', '?')] = total.get(lv.get('link_url', '?'), 0) + int(lv.get('value', 0) or 0)
        c = {'total': total, 'fetched': now.isoformat(timespec='seconds')}
        daily = [d for d in (data.get('clicks') or {}).get('daily', []) if d['date'] != now.date().isoformat()]
        c['daily'] = (daily + [{'date': now.date().isoformat(), 'sum': sum(total.values())}])[-60:]
        data['clicks'] = c
        print(f'Link tıklamaları: {sum(total.values())}')
    except RuntimeError as e:
        data['clicks'] = {**(data.get('clicks') or {}), 'error': str(e)[:200]}
        print(f'Link tıklamaları alınamadı: {e}')
    try:
        res = api('GET', 'me/threads_insights', {'metric': 'views', 'since': int((now - timedelta(days=30)).timestamp()),
                                                 'until': until}, token).get('data', [])
        pv = dict(data.get('profile_views') or {})
        for item in res:
            for v in item.get('values') or []:
                when = v.get('end_time', '')[:10]
                if when:
                    pv[when] = int(v.get('value', 0) or 0)
        data['profile_views'] = dict(sorted(pv.items())[-90:])
    except RuntimeError as e:
        print(f'Profil görüntülenmeleri alınamadı: {e}')


def build_rows(data, state, posts):
    """insights.json'daki gönderi ölçümlerini plandaki bilgilerle (seri, saat, biçim, kanca tipi) birleştirir."""
    rows = []
    for n, m in data['posts'].items():
        p = posts.get(n)
        if not p:
            continue
        start = p['text'].split('\n')[0][:40].replace('|', '/')
        kind = (state['posted'].get(n) or {}).get('kind') or media_kind(p)
        rows.append({**m, 'n': int(n), 'date': p['date'], 'time': p['time'], 'series': p['series'], 'start': start,
                     'kind': kind, 'hook': hook_of(p), 'when': slot_time(p), 'eng': sum(m[k] for k in ENGAGE)})
    rows.sort(key=lambda r: r['when'])
    return rows


def offline_report():
    """API'ye gitmeden, mevcut insights.json'dan insights.md'yi yeniden yazar (plan değişince tablolar güncellensin)."""
    data = load('insights.json', {'posts': {}, 'followers': []})
    fetched = [v.get('fetched') for v in data['posts'].values() if v.get('fetched')]
    now = max(datetime.fromisoformat(x) for x in fetched).astimezone(TZ) if fetched else datetime.now(TZ)
    rows = build_rows(data, load('state.json', {'posted': {}}), {str(p['n']): p for p in load('posts.json')})
    (ROOT / 'insights.md').write_text(report(rows, data, now), encoding='utf-8')
    print(f'insights.md yeniden yazıldı ({len(rows)} gönderi, API kullanılmadı).')


def main():
    if '--rapor' in sys.argv:
        return offline_report()
    token = (os.environ.get('THREADS_TOKEN_LIVE') or os.environ.get('THREADS_TOKEN', '')).strip()
    if not token:
        sys.exit('THREADS_TOKEN tanımlı değil.')
    now = datetime.now(TZ)
    state = load('state.json', {'posted': {}})
    posts = {str(p['n']): p for p in load('posts.json')}
    data = load('insights.json', {'posts': {}, 'followers': []})

    first_id = next(iter(state['posted'].values()), {}).get('id')
    try:
        if first_id:
            fetch(token, first_id)
    except RuntimeError as e:
        warn('Token\'da `threads_manage_insights` izni yok gibi görünüyor. README\'deki “İstatistikler” bölümündeki '
             f'adımlarla izni ekleyip yeni token üret ve THREADS_TOKEN\'ı güncelle. Hata: {e}')
        return

    errors = 0
    for n, rec in state['posted'].items():
        try:
            m = fetch(token, rec['id'])
        except RuntimeError as e:
            errors += 1
            print(f'#{n}: {e}')
            continue
        if rec.get('reply_id') and m['replies']:        # botun kendi ilk yorumu etkileşim sayılmasın
            m['replies'] -= 1
        data['posts'][n] = {**m, 'at': rec['at'], 'fetched': now.isoformat(timespec='seconds')}

    try:
        res = api('GET', 'me/threads_insights', {'metric': 'followers_count'}, token).get('data', [])
        count = int(value(res[0])) if res else None
    except RuntimeError as e:
        print(f'Takipçi sayısı alınamadı: {e}')
        count = None
    if count is not None:
        today = now.date().isoformat()
        data['followers'] = [f for f in data['followers'] if f['date'] != today] + [{'date': today, 'count': count}]
    user_metrics(token, data, now)
    replies_metrics(token, data, state, now)

    save('insights.json', data)
    rows = build_rows(data, state, posts)
    md = report(rows, data, now)
    (ROOT / 'insights.md').write_text(md, encoding='utf-8')
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary, 'a', encoding='utf-8') as f:
            f.write(md)
    print(f'{len(rows)} gönderinin istatistiği güncellendi' + (f', {errors} gönderi alınamadı' if errors else '') +
          (f'. Takipçi: {count}' if count is not None else ''))


if __name__ == '__main__':
    main()
