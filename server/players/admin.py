import os
import json

OYUNCU_ADI = "lolgamer"
oyuncu_dosyasi = OYUNCU_ADI + ".plr"

print(f"'{OYUNCU_ADI}' adlı oyuncu için admin yetkisi veriliyor...")
print(f"Hedef dosya: {oyuncu_dosyasi}")

if not os.path.exists(oyuncu_dosyasi):
    print("Dosya bulunamadı!")
    exit()

try:
    with open(oyuncu_dosyasi, "r", encoding="utf-8") as f:
        tum_veriler = json.load(f)

    oyuncu_verisi = tum_veriler.get("data", {})

    oyuncu_verisi["admin"] = 1
    oyuncu_verisi["builder"] = 1
    oyuncu_verisi["moderator"] = 1

    tum_veriler["data"] = oyuncu_verisi

    with open(oyuncu_dosyasi, "w", encoding="utf-8") as f:
        json.dump(tum_veriler, f, indent=4)

    print("Başarılı! Admin verildi.")

except Exception as e:
    print("Hata:", e)

input("Kapatmak için Enter...")