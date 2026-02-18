from bs4 import BeautifulSoup
import logging

log = logging.getLogger()


class IcerikCekici:
    def metin_al(self, cevap):
        if not cevap:
            return None

        tur = cevap.headers.get("Content-Type", "")

        if "text/html" in tur:
            return self._html_metin(cevap.text)

        return None

    def _html_metin(self, html):
        soup = BeautifulSoup(html, 'html.parser')

        icerik_div = soup.find("div", class_="WordSection1")
        if not icerik_div:
            icerik_div = soup.find("div", id="html-content")
        if not icerik_div:
            icerik_div = soup.find("body")

        if not icerik_div:
            return None

        for etiket in icerik_div.find_all(["script", "style", "head"]):
            etiket.decompose()

        satirlar = []
        gorulenler = set()

        for paragraf in icerik_div.find_all(["p", "td"], recursive=True):
            alt_bloklar = paragraf.find_all(["p", "td"], recursive=True)
            if alt_bloklar:
                continue

            metin = paragraf.get_text(strip=True)
            if not metin:
                continue

            if metin in gorulenler:
                continue

            gorulenler.add(metin)
            satirlar.append(metin)

        if not satirlar:
            ham = icerik_div.get_text(separator="\n", strip=True)
            if ham:
                benzersiz = []
                gorulenler2 = set()
                for satir in ham.split("\n"):
                    satir = satir.strip()
                    if satir and satir not in gorulenler2:
                        gorulenler2.add(satir)
                        benzersiz.append(satir)
                return "\n".join(benzersiz) if benzersiz else None
            return None

        return "\n".join(satirlar)
