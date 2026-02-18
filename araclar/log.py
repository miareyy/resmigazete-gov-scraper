import logging
import sys


def log_piramidi():
    return {
        "bilgi": logging.INFO,
        "hata": logging.ERROR,
        "uyari": logging.WARNING,
        "hepsi": logging.DEBUG
    }


def ayarla(seviye="bilgi"):
    piramit = log_piramidi()
    log_seviye = piramit.get(seviye, logging.INFO)

    logging.basicConfig(
        level=log_seviye,
        format='%(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

    return logging.getLogger()
