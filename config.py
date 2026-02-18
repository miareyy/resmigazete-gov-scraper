import os

URL = "https://www.resmigazete.gov.tr"

BASLIKLAR = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "tr-TR,tr;q=0.9"
}

KLASOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "veri")

ZAMAN_ASIMI = 15

TEKRAR_DENEME = 5

BEKLEME = 1