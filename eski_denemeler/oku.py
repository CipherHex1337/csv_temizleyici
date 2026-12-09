import pandas as pd
df=pd.read_csv("musteriler.csv",encoding="utf-8")
print("Toplam okunan satır sayısı:",len(df))
print(df)