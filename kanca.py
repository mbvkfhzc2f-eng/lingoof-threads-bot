#!/usr/bin/env python3
"""Kanca (gönderinin ilk satırı) yardımcıları: tip sınıflandırma ve plan denetimi.

Threads'te okur ilk satırda durur ya da kaydırıp geçer; bu yüzden her gönderinin ilk satırı bir kancadır
ve seri adı tek başına ilk satır olamaz. Kanca tipleri ve yöntem: HOOKLAR.md.

- `hook_tipi`: posts.json'da her gönderinin kanca tipi (aşağıdaki TIPLER). İstatistiklerde "Kanca tipine göre"
  tablosu bununla çıkar; böylece hangi kanca tipinin işe yaradığı ölçülür.
- Alanı olmayan eski gönderiler için `tahmin()` ilk satıra bakarak tipi kestirir (yalnızca geçmişi okumak için).
Yalnızca Python standart kütüphanesi kullanılır.
"""
import re

TIPLER = {
    'sahne': 'okuru gerçek bir ana koyar (mülakat, kafe, Erasmus grubu)',
    'soru': 'okura doğrudan soru sorar',
    'hata': 'yaygın bir hatayı ya da yanlış anlamayı yakalar',
    'merak': 'şaşırtan bir bilgi ya da merak boşluğu açar',
    'liste': 'sayılı bir fayda vaat eder (5 cümle, 3 soru)',
    'fayda': 'sayısız, doğrudan fayda ya da "kaydet" vaadi',
    'karşıt': 'yaygın inanışa karşı çıkar',
    'duygu': 'tanıdık bir his ya da itiraf',
    'etiket': 'yalnızca seri adı (eski düzen; yeni gönderide kullanılmaz)',
    'diğer': 'sınıflandırılamayan',
}

_KELIME = re.compile(r"[\w'’]+", re.UNICODE)


def ilk_satir(text):
    for line in (text or '').split('\n'):
        if line.strip():
            return line.strip()
    return ''


def _kelimeler(s):
    return [w.lower() for w in _KELIME.findall(s or '')]


def seri_etiketi_mi(post):
    """İlk satır seri adından ibaret mi (ör. "Cuma modu 🥱", "Bunu biliyor muydun? 📝")?
    Seri adından sonra en az 4 kelime gelmiyorsa kanca yok sayılır."""
    first = _kelimeler(ilk_satir(post.get('text', '')))
    seri = _kelimeler(post.get('series', ''))
    if not seri or len(first) < len(seri):
        return False
    norm = lambda ws: [w.replace('’', "'") for w in ws]
    if norm(first[:len(seri)]) != norm(seri):
        return False
    return len(first) - len(seri) < 4


_SAYI = re.compile(r"\b(\d+|iki|üç|dört|beş|altı|yedi|sekiz|dokuz|on)\s+(\w+\s+)?(cümle|şey|adım|kelime|ipucu|hata|soru|"
                   r"yol|kalıp|ifade|iş|kısaltma|phrasal|kural|fark)", re.IGNORECASE)
_HATA = re.compile(r"(değil|yanlış|diyorsan|dersen|deme\b|karıştır|sanma|tuzak|hata|“[^”]+” değil)", re.IGNORECASE)
_SAHNE = re.compile(r"\w+(yorsun|dın|din|dun|dün|tın|tin|tun|tün|sın|sin|sun|sün)\b|\b(mülakat|kafede|otelde|"
                    r"toplantı|erasmus'ta|work & travel'da|resepsiyon|arkadaşın|hocan|müdürün|garson|işveren|"
                    r"havalimanı|pasaport|menü|bagaj)", re.IGNORECASE)
_FAYDA = re.compile(r"(kaydet|lazım olacak|işine yarar|hazırlanıyorsan|yaklaşıyorsa|senin için|netleştirelim|"
                    r"nasıl geliştirilir|nasıl yapılır)", re.IGNORECASE)
_MERAK = re.compile(r"(aslında|\bbile\b|saklanıyor|biliyor musun|adı var|okunmuyor|birebir karşılığı yok|sır\b)",
                    re.IGNORECASE)
_DUYGU = re.compile(r"(itiraf|çekiniyorsan|utan|kafamın içi|dürüst|tanıdık|korku)", re.IGNORECASE)


def tahmin(post):
    """Kanca tipini ilk satırdan kestirir (hook_tipi alanı olmayan eski gönderiler için)."""
    if seri_etiketi_mi(post):
        return 'etiket'
    first = ilk_satir(post.get('text', ''))
    low = first.lower()
    if 'biliyor muydun' in low or _MERAK.search(first):
        return 'merak'
    if _SAYI.search(first):
        return 'liste'
    if _HATA.search(first):
        return 'hata'
    if _DUYGU.search(first):
        return 'duygu'
    if _FAYDA.search(first):
        return 'fayda'
    if '?' in re.sub(r'“[^”]*”|"[^"]*"', '', first):   # tırnak içindeki İngilizce soru sahnedir, okura soru değil
        return 'soru'
    if _SAHNE.search(first) or '“' in first:
        return 'sahne'
    return 'diğer'


def hook_of(post):
    """Gönderinin kanca tipi: varsa plandaki hook_tipi, yoksa tahmin."""
    t = (post.get('hook_tipi') or '').strip()
    return t if t in TIPLER else tahmin(post)


def kanca_sorunlari(post, zorunlu=True):
    """Paylaşılmamış bir gönderinin kanca sorunları (plan denetimi için)."""
    out = []
    if seri_etiketi_mi(post):
        out.append(f'ilk satır yalnızca seri adı, kanca yok: "{ilk_satir(post.get("text", ""))[:40]}" (HOOKLAR.md)')
    t = post.get('hook_tipi')
    if t is None:
        if zorunlu:
            out.append('hook_tipi alanı yok (HOOKLAR.md › Kanca tipleri)')
    elif t not in TIPLER or t == 'etiket':
        out.append(f'hook_tipi geçersiz: {t}')
    return out
