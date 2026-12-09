import pandas as pd

# 1. CSV dosyasını oku
df = pd.read_csv("musteriler.csv", encoding="utf-8")
onceki_satir = len(df)

# 2. Metin sütunlarındaki baştaki ve sondaki boşlukları temizle
for sutun in df.select_dtypes(include="object").columns:
    df[sutun] = df[sutun].str.strip()

# 3. Tekrar eden satırları sil (ilk kaydı tutar)
df = df.drop_duplicates()
sonraki_satir = len(df)

# 4. Temizlenen veriyi yeni CSV ve Excel dosyalarına kaydet
df.to_csv("temiz_musteriler.csv", index=False, encoding="utf-8-sig")
df.to_excel("temiz_musteriler.xlsx", index=False)

print("Önceki satır sayısı:", onceki_satir)
print("Temizlik sonrası satır sayısı:", sonraki_satir)
print("Silinen tekrar satır sayısı:", onceki_satir - sonraki_satir)
print("\nKaydedilen dosyalar: temiz_musteriler.csv ve temiz_musteriler.xlsx")
print(df)