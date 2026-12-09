import pandas as pd  #pandas'ı pd adıyla çağırır
df = pd.read_csv("buyuk_musteri_listesi.csv", encoding="utf-8")  #CSV'yi okuyup df değişkenine koyar
print(pd.__version__)  #pandas'ın sürümünü yazdırır
print(df.dtypes)  #her sütunun tipini yazdırır
print(df.select_dtypes(include="object").columns)  #veriyi_temizle'nin metin sütunu diye bulduğu sütunların adlarını yazdırır