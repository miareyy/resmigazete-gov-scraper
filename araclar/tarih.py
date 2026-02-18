from datetime import datetime, timedelta


def bugun():
    return datetime.now().strftime("%d.%m.%Y")


def tarih_ayristir(tarih_str):
    gun, ay, yil = tarih_str.split('.')
    return gun, ay, yil


def tarih_nesnesi(tarih_str):
    return datetime.strptime(tarih_str, "%d.%m.%Y")


def tarih_metni(tarih_obj):
    return tarih_obj.strftime("%d.%m.%Y")


def tarih_araligi(baslangic, bitis):
    baslangic_tarihi = tarih_nesnesi(baslangic)
    bitis_tarihi = tarih_nesnesi(bitis)

    tarihler = []
    mevcut = baslangic_tarihi

    while mevcut <= bitis_tarihi:
        tarihler.append(tarih_metni(mevcut))
        mevcut += timedelta(days=1)

    return tarihler


def onceki_sonraki_bul(html):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, 'html.parser')

    onceki = None
    sonraki = None

    onceki_link = soup.find("a", title="Önceki Sayı")
    if onceki_link:
        href = onceki_link.get("href", "").strip("/")
        if href:
            onceki = href

    sonraki_link = soup.find("a", title="Sonraki Sayı")
    if sonraki_link:
        href = sonraki_link.get("href", "").strip("/")
        if href:
            sonraki = href

    return onceki, sonraki
