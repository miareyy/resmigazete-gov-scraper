import os
import logging
from config import KLASOR

log = logging.getLogger()


class Pdf:
    def indir(self, icerik, tarih, dosya_adi=None):
        if not icerik:
            return None

        try:
            gun, ay, yil = tarih.split('.')
        except ValueError:
            log.error(f"  tarih formati hatali: {tarih}")
            return None

        hedef_yol = os.path.join(KLASOR, yil, ay, "pdf")
        os.makedirs(hedef_yol, exist_ok=True)

        if not dosya_adi:
            dosya_adi = f"{tarih}.pdf"

        tam_yol = os.path.join(hedef_yol, dosya_adi)

        try:
            with open(tam_yol, 'wb') as f:
                f.write(icerik)

            log.info(f"  pdf indirildi: {tam_yol}")
            return tam_yol

        except IOError as hata:
            log.error(f"  yazma hatasi: {hata}")
            return None
