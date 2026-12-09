import random
import pandas as pd

isimler = ["  Ahmet Yılmaz", "Ayşe Kaya  ", " Mehmet Demir ", "Fatma Çelik", "  Can Öztürk  ", "Zeynep Arslan", "AHMET YILMAZ", "Selin Aydın"]
sehirler = ["İstanbul ", " Ankara", " İzmir ", "Eskişehir", " Bursa  ", "Antalya", "İSTANBUL", "Bursa"]
epostalar = ["ahmet@mail.com", "ayse@mail.com ", " mehmet@mail.com", "fatma@mail.com", "can@mail.com", "zeynep@mail.com", "AHMET@MAIL.COM", None]

satirlar = []
for i in range(1200):
    idx = random.randint(0, len(isimler) - 1)
    satirlar.append({
        "Ad_Soyad": isimler[idx],
        "Sehir": sehirler[idx],
        "Eposta": epostalar[idx],
        "Durum": " Aktif " if i % 2 == 0 else "Pasif  "
    })

df = pd.DataFrame(satirlar)
df.to_excel("buyuk_musteri_listesi.xlsx", index=False)
df.to_csv("buyuk_musteri_listesi.csv", index=False, encoding="utf-8-sig")

print("1200 satırlık kirli Excel ve CSV dosyaları oluşturuldu!")