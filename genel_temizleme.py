from pathlib import Path
import pandas as pd


def dosyayi_oku(dosya_yolu: Path) -> pd.DataFrame:
    uzanti = dosya_yolu.suffix.lower()

    if uzanti == ".csv":
        try:
            return pd.read_csv(dosya_yolu, encoding="utf-8")
        except UnicodeDecodeError:
            return pd.read_csv(dosya_yolu, encoding="cp1254")
    elif uzanti == ".xlsx":
        return pd.read_excel(dosya_yolu)
    else:
        raise ValueError(f"Desteklenmeyen dosya uzantısı: {uzanti}")


def metni_normallestir(seri: pd.Series) -> pd.Series:
    return seri.str.replace("İ", "i").str.replace("I", "i").str.replace("ı", "i").str.lower()


def veriyi_temizle(df: pd.DataFrame) -> pd.DataFrame:
    for sutun in df.columns:
        if pd.api.types.is_string_dtype(df[sutun]):
            df[sutun] = df[sutun].str.strip()

    anahtar_df = df.copy()
    for sutun in anahtar_df.columns:
        if pd.api.types.is_string_dtype(anahtar_df[sutun]):
            anahtar_df[sutun] = metni_normallestir(anahtar_df[sutun])

    tekrar_maskesi = anahtar_df.duplicated()
    return df[~tekrar_maskesi]


def dosyayi_kaydet(df: pd.DataFrame, kaynak_yolu: Path, cikti_uzantisi: str | None = None) -> Path:
    hedef_uzanti = (cikti_uzantisi or kaynak_yolu.suffix).lower()
    if not hedef_uzanti.startswith("."):
        hedef_uzanti = "." + hedef_uzanti

    cikti_yolu = kaynak_yolu.with_name(f"temiz_{kaynak_yolu.stem}{hedef_uzanti}")

    if hedef_uzanti == ".csv":
        df.to_csv(cikti_yolu, index=False, encoding="utf-8-sig")
    elif hedef_uzanti == ".xlsx":
        df.to_excel(cikti_yolu, index=False)
    else:
        raise ValueError(f"Desteklenmeyen çıktı uzantısı: {hedef_uzanti}")

    return cikti_yolu


def otomasyonu_calistir(girdi_dosyasi: str, cikti_uzantisi: str | None = None) -> None:
    kaynak_yolu = Path(girdi_dosyasi)

    if not kaynak_yolu.exists():
        print(f"Hata: Dosya bulunamadı -> {kaynak_yolu}")
        return

    try:
        df = dosyayi_oku(kaynak_yolu)
        onceki_satir = len(df)

        df_temiz = veriyi_temizle(df)
        sonraki_satir = len(df_temiz)

        cikti_yolu = dosyayi_kaydet(df_temiz, kaynak_yolu, cikti_uzantisi)

        print(f"Kaynak dosya: {kaynak_yolu}")
        print(f"Önceki satır sayısı: {onceki_satir}")
        print(f"Temizlenmiş satır sayısı: {sonraki_satir}")
        print(f"Silinen tekrar satır sayısı: {onceki_satir - sonraki_satir}")
        print(f"Yeni dosya kaydedildi: {cikti_yolu}")
    except pd.errors.EmptyDataError:
        print("Hata: Dosya boş veya okunabilir veri içermiyor.")
    except PermissionError:
        print("Hata: Dosya başka bir programda açık olabilir. Kapatıp tekrar deneyin.")
    except ValueError as hata:
        print(f"Hata: {hata}")
    except Exception as hata:
        print(f"Beklenmeyen bir hata oluştu: {hata}")


if __name__ == "__main__":
    secilen_dosya = input("Temizlenecek CSV veya Excel dosya yolunu girin: ").strip().strip('"')
    otomasyonu_calistir(secilen_dosya)