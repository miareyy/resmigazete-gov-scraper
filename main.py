import sys
import os
import time
from araclar import log, tarih
from scraper.ag import Ag
from scraper.ayristirici import Ayristirici
from scraper.icerik import IcerikCekici
from kayit.dosya import Dosya
from kayit.pdf import Pdf
from config import BEKLEME


def tek_tarih(hedef_tarih, icerik_cek=False, pdf_indir_flag=False, tekrar=False):
    ag = Ag()
    ayristirici = Ayristirici()
    dosya = Dosya()
    icerik_cekici = IcerikCekici()
    pdf = Pdf()

    if not tekrar and dosya.zaten_var(hedef_tarih):
        print(f"  {hedef_tarih} zaten mevcut, atlaniyor")
        time.sleep(3)
        os.system('cls')
        return dosya.oku(hedef_tarih)

    html = ag.html_al(hedef_tarih)
    if not html:
        return None

    veri = ayristirici.coz(html, hedef_tarih)
    if not veri:
        return None

    if icerik_cek:
        for madde in veri["icerik"]:
            if madde["tur"] == "html" and madde["link"]:
                cevap = ag.icerik_al(madde["link"])
                metin = icerik_cekici.metin_al(cevap)
                if metin:
                    madde["metin"] = metin
                time.sleep(BEKLEME)

    if pdf_indir_flag and veri["meta"].get("pdf"):
        pdf_icerik = ag.pdf_indir(veri["meta"]["pdf"])
        pdf.indir(pdf_icerik, hedef_tarih)

    dosya.kaydet(veri)
    return veri


def tarih_araligi_cek(baslangic, bitis, icerik_cek=False, pdf_indir_flag=False, tekrar=False):
    tarihler = tarih.tarih_araligi(baslangic, bitis)
    print(f"  {len(tarihler)} tarih islenecek: {baslangic} - {bitis}")

    sonuclar = []
    for i, t in enumerate(tarihler, 1):
        print(f"\n  [{i}/{len(tarihler)}] {t}")
        sonuc = tek_tarih(t, icerik_cek, pdf_indir_flag, tekrar)
        sonuclar.append({"tarih": t, "sonuc": sonuc})
        time.sleep(BEKLEME)

    basarili = sum(1 for s in sonuclar if s["sonuc"] and s["sonuc"].get("icerik"))
    print(f"\n  {basarili}/{len(tarihler)} tarih islendi")
    return sonuclar


def menu():
    print()
    print("  Resmi Gazete")
    print(f"  {tarih.bugun()}")
    print()
    print("  1. Bugunun gazetesini cek")
    print("  2. Belirli bir tarihi cek")
    print("  3. Tarih araligi cek")
    print("  4. Cikis")
    print()

    secim = input("  Secim: ").strip()
    return secim


def basla():
    logger = log.ayarla()

    if len(sys.argv) > 1:
        hedef = sys.argv[1]

        if "-" in hedef:
            parcalar = hedef.split("-")
            if len(parcalar) == 2:
                tarih_araligi_cek(parcalar[0].strip(), parcalar[1].strip())
                return

        tek_tarih(hedef)
        return

    while True:
        secim = menu()

        if secim == "1":
            tek_tarih(tarih.bugun())

        elif secim == "2":
            hedef = input("  Tarih (GG.AA.YYYY): ").strip()
            if not hedef:
                print("  tarih bos birakilamaz")
                continue

            icerik = input("  Icerik metni de cekilsin mi? (e/h): ").strip().lower()
            pdf_sec = input("  PDF indirilsin mi? (e/h): ").strip().lower()

            tek_tarih(hedef, icerik_cek=(icerik == "e"), pdf_indir_flag=(pdf_sec == "e"))

        elif secim == "3":
            bas = input("  Baslangic tarihi (GG.AA.YYYY): ").strip()
            bit = input("  Bitis tarihi (GG.AA.YYYY): ").strip()

            if not bas or not bit:
                print("  tarihler bos birakilamaz")
                continue

            icerik = input("  Icerik metni de cekilsin mi? (e/h): ").strip().lower()
            pdf_sec = input("  PDF indirilsin mi? (e/h): ").strip().lower()

            tarih_araligi_cek(bas, bit, icerik_cek=(icerik == "e"), pdf_indir_flag=(pdf_sec == "e"))

        elif secim == "4":
            break

        else:
            print("  gecersiz secim")


if __name__ == "__main__":
    basla()