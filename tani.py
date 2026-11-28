#!/usr/bin/env python3
"""Salt okunur tanı: token'ın izinleri ve yanıt/arama uç noktalarına erişim. Hiçbir şey paylaşmaz, değiştirmez.

Hesabın büyümesinde yanıtların payını ölçebilmek için LINGOOF'un başkalarının gönderilerine yazdığı yanıtlar
(`me/replies`) okunabiliyor mu, okunabiliyorsa son yanıtların görüntülenmeleri ne, bunu gösterir.
"""
import os
import sys

from bot import api, load

FIELDS = 'id,text,timestamp,permalink,root_post{id,username},replied_to{id}'


def main():
    token = (os.environ.get('THREADS_TOKEN_LIVE') or os.environ.get('THREADS_TOKEN', '')).strip()
    if not token:
        sys.exit('THREADS_TOKEN tanımlı değil.')
    try:
        d = api('GET', 'debug_token', {'input_token': token}, token).get('data', {})
        print('İzinler:', ', '.join(sorted(d.get('scopes') or [])) or '(boş)', '· geçerli:', d.get('is_valid'))
    except RuntimeError as e:
        print('debug_token okunamadı:', e)
    try:
        res = api('GET', 'me/replies', {'fields': 'id,text,timestamp,permalink,username,is_reply,root_post,replied_to,has_replies', 'limit': 50}, token)
        items = res.get('data', [])
        print(f'me/replies: {len(items)} yanıt okundu; örnek alanlar: {sorted(items[0].keys()) if items else "-"}')
        if items:
            print('  örnek:', {k: (v if k != 'text' else v[:40]) for k, v in items[0].items()})
        state = load('state.json', {'posted': {}})
        ours = {v['id'] for v in state['posted'].values()} | {v.get('reply_id') for v in state['posted'].values() if v.get('reply_id')}
        others = [r for r in items if (r.get('root_post') or {}).get('id') not in ours]
        print(f'  başkalarının gönderilerine yazılan (son 50 içinde): {len(others)}')
        total = 0
        for r in others[:25]:
            try:
                m = api('GET', f'{r["id"]}/insights', {'metric': 'views,likes,replies'}, token).get('data', [])
                got = {x['name']: ((x.get('values') or [{}])[-1].get('value', 0) if 'values' in x else x.get('total_value', {}).get('value', 0)) for x in m}
            except RuntimeError as e:
                got = {'hata': str(e)[:80]}
            total += int(got.get('views', 0) or 0)
            print(f'  {r.get("timestamp", "")[:16]} {r.get("permalink", "")[-12:]} {got} · {(r.get("text") or "")[:50]!r}')
        print(f'  bu yanıtların toplam görüntülenmesi: {total}')
        print('  sonraki sayfa var mı:', bool((res.get('paging') or {}).get('cursors', {}).get('after')))
    except RuntimeError as e:
        print('me/replies okunamadı:', e)
    for kw in ('ingilizce',):
        try:
            res = api('GET', 'keyword_search', {'q': kw, 'search_type': 'RECENT', 'fields': 'id,username,timestamp', 'limit': 5}, token)
            users = {x.get('username') for x in res.get('data', [])}
            print(f'keyword_search "{kw}": {len(res.get("data", []))} sonuç, yazarlar: {sorted(u for u in users if u)[:5]}')
        except RuntimeError as e:
            print(f'keyword_search okunamadı: {e}')


if __name__ == '__main__':
    main()
