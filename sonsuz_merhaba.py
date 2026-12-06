#!/usr/bin/env python3
# sonsuz-dongude-merhaba
# Bu kod gerçekten çalışır. Sonsuza kadar "Merhaba" der ve ara sıra saçmalar.
# Ctrl+C ile kurtulabilirsin. Belki.

import time
import random

saçma_mesajlar = [
    "Bu mesaj önceki mesajdan daha önemli.",
    "Kayyum onayladı, devam et.",
    "Döngü kırılıyor... şaka şaka, kırılmıyor.",
    "Merhaba demek zorundayım, yoksa evren çöker.",
    "Bu satırı okuyan kişi şu an zaman kaybediyor.",
    "Gizli not: Bu repo tamamen masumdur.",
    "Sayılar önemli değil, merhaba önemli.",
    "Bir sonraki merhaba öncekinden daha merhaba.",
]

def sonsuz_merhaba():
    print("=== SONSUZ DÖNGÜDE MERHABA SİSTEMİ BAŞLATILDI ===")
    print("Bu programın amacı yoktur. Ama çok ciddi görünüyor.")
    print("Başlamak için Enter'a bas...")
    input()
    
    sayac = 0
    while True:
        print(f"Merhaba Dünya! (#{sayac})")
        if random.random() < 0.3:
            print(f"  -> {random.choice(saçma_mesajlar)}")
        time.sleep(random.uniform(0.5, 2.0))
        sayac += 1
        if sayac > 999999:
            print("Sayac taştı, sıfırlanıyor. Ama döngü devam.")
            sayac = 0

if __name__ == "__main__":
    try:
        sonsuz_merhaba()
    except KeyboardInterrupt:
        print("\n\nDöngüden çıktın. Evren hala yerinde. Tebrikler.")
        print("Bu ciddi bir çıkıştı. Ama değildi.")
