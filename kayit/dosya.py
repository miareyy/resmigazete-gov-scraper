import json
import os
import logging
from config import KLASOR

log = logging.getLogger()


class Dosya:
    def kaydet(self, veri):
        if not veri:
            return None

        if not veri.get('icerik'):
            return None

        tarih = veri['meta']['tarih']
        try:
            gun, ay, yil = tarih.split('.')
        except ValueError:
            log.error(f"  tarih formati hatali: {tarih}")
            return None

        hedef_yol = os.path.join(KLASOR, yil, ay)
        os.makedirs(hedef_yol, exist_ok=True)

        dosya_adi = f"{tarih}.json"
        tam_yol = os.path.join(hedef_yol, dosya_adi)

        try:
            with open(tam_yol, 'w', encoding='utf-8') as f:
                json.dump(veri, f, ensure_ascii=False, indent=4)

            log.info(f"  kaydedildi: {tam_yol}")
            return tam_yol

        except IOError as hata:
            log.error(f"  yazma hatasi: {hata}")
            return None

    def zaten_var(self, tarih):
        try:
            gun, ay, yil = tarih.split('.')
        except ValueError:
            return False

        tam_yol = os.path.join(KLASOR, yil, ay, f"{tarih}.json")
        return os.path.exists(tam_yol)

    def oku(self, tarih):
        try:
            gun, ay, yil = tarih.split('.')
        except ValueError:
            return None

        tam_yol = os.path.join(KLASOR, yil, ay, f"{tarih}.json")

        if not os.path.exists(tam_yol):
            return None

        try:
            with open(tam_yol, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (IOError, json.JSONDecodeError):
            return None
