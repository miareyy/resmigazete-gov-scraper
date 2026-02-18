from bs4 import BeautifulSoup
from urllib.parse import urljoin
from config import URL
import re
import logging

log = logging.getLogger()


def temizle(yazi):
    if not yazi:
        return ""
    return yazi.replace('\xa0', ' ').replace('\n', ' ').strip()


def sayi_bul(yazi):
    if not yazi:
        return None
    bul = re.search(r'(\d+)\s+Sayılı', yazi)
    if bul:
        return bul.group(1)
    return None


class Ayristirici:
    def coz(self, html, tarih):
        soup = BeautifulSoup(html, 'html.parser')
        govde = soup.find("div", id="html-content")

        if not govde:
            log.error("  icerik bulunamadi")
            return None

        baslik_tag = soup.find("span", id="spanGazeteTarih")
        ham_baslik = temizle(baslik_tag.get_text()) if baslik_tag else ""
        sayi = sayi_bul(ham_baslik)

        mukerrer = self._mukerrer_kontrol(soup)

        pdf_link = self._pdf_bul(soup)

        onceki, sonraki = self._navigasyon_bul(soup)

        cikti = {
            "meta": {
                "tarih": tarih,
                "baslik": ham_baslik,
                "sayi": sayi,
                "mukerrer": mukerrer,
                "pdf": pdf_link,
                "onceki_tarih": onceki,
                "sonraki_tarih": sonraki
            },
            "icerik": []
        }

        ana_baslik = "Genel"
        alt_baslik = None

        elemanlar = govde.find_all("div", recursive=False)

        for el in elemanlar:
            siniflar = el.get("class", [])

            if "html-title" in siniflar:
                ana_baslik = temizle(el.get_text())
                alt_baslik = None

            elif "html-subtitle" in siniflar:
                alt_baslik = temizle(el.get_text())

            elif "fihrist-item" in siniflar:
                link_tag = el.find("a")
                if link_tag:
                    metin = temizle(link_tag.get_text())
                    link = link_tag.get("href")
                    tam_link = urljoin(URL, link) if link else None
                    tur = "pdf" if link and link.endswith(".pdf") else "html"

                    cikti["icerik"].append({
                        "kategori": ana_baslik,
                        "alt": alt_baslik,
                        "baslik": metin,
                        "link": tam_link,
                        "tur": tur
                    })

        log.info(f"  {len(cikti['icerik'])} kayit bulundu")
        return cikti

    def _mukerrer_kontrol(self, soup):
        baslik = soup.find("span", id="spanGazeteTarih")
        if baslik:
            metin = baslik.get_text().lower()
            if "mükerrer" in metin:
                return True
        return False

    def _pdf_bul(self, soup):
        pdf_btn = soup.find("a", id="btnPdfGoruntule")
        if pdf_btn:
            return pdf_btn.get("href")
        return None

    def _navigasyon_bul(self, soup):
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
