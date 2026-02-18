import requests
import logging
import time
import urllib3
from config import URL, BASLIKLAR, ZAMAN_ASIMI, TEKRAR_DENEME, BEKLEME

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

log = logging.getLogger()


class Ag:
    def __init__(self):
        self.oturum = requests.Session()
        self.oturum.headers.update(BASLIKLAR)
        self.oturum.verify = False

    def html_al(self, tarih):
        hedef = f"{URL}/{tarih}"
        log.info(f"  {hedef}")

        for deneme in range(1, TEKRAR_DENEME + 1):
            try:
                cevap = self.oturum.get(hedef, timeout=ZAMAN_ASIMI)
                cevap.raise_for_status()
                cevap.encoding = self._kodlama_bul(cevap)
                return cevap.text

            except requests.exceptions.RequestException:
                if deneme < TEKRAR_DENEME:
                    time.sleep(BEKLEME * deneme)

        log.error(f"  baglanti basarisiz")
        return None

    def icerik_al(self, link):
        for deneme in range(1, TEKRAR_DENEME + 1):
            try:
                cevap = self.oturum.get(link, timeout=ZAMAN_ASIMI)
                cevap.raise_for_status()
                cevap.encoding = self._kodlama_bul(cevap)
                return cevap
            except requests.exceptions.RequestException:
                if deneme < TEKRAR_DENEME:
                    time.sleep(BEKLEME * deneme)

        return None

    def pdf_indir(self, link):
        for deneme in range(1, TEKRAR_DENEME + 1):
            try:
                cevap = self.oturum.get(link, timeout=ZAMAN_ASIMI, stream=True)
                cevap.raise_for_status()
                return cevap.content
            except requests.exceptions.RequestException:
                if deneme < TEKRAR_DENEME:
                    time.sleep(BEKLEME * deneme)

        return None

    def _kodlama_bul(self, cevap):
        tur = cevap.headers.get("Content-Type", "")

        if "charset=" in tur:
            for parca in tur.split(";"):
                parca = parca.strip()
                if parca.startswith("charset="):
                    return parca.split("=")[1].strip()

        icerik = cevap.content[:1024].decode("ascii", errors="ignore").lower()

        if "windows-1254" in icerik:
            return "windows-1254"
        if "iso-8859-9" in icerik:
            return "iso-8859-9"

        return "utf-8"
