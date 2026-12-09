from pathlib import Path
import pandas as pd
import pytest

from genel_temizleme import dosyayi_kaydet, dosyayi_oku, otomasyonu_calistir, veriyi_temizle


def test_bosluk_ve_tekrar_temizligi():
    df = pd.DataFrame({
        "Ad_Soyad": ["  Ali Yılmaz", "Ali Yılmaz  ", "Ayşe Demir "],
        "Sehir": ["Ankara ", "Ankara", " İzmir  "],
    })

    temiz = veriyi_temizle(df)

    assert len(temiz) == 2
    assert list(temiz["Ad_Soyad"]) == ["Ali Yılmaz", "Ayşe Demir"]
    assert list(temiz["Sehir"]) == ["Ankara", "İzmir"]


def test_csv_okuma_ve_kaydetme(tmp_path: Path):
    kaynak = tmp_path / "ornek.csv"
    kaynak.write_text("Ad,Sehir\n  Mehmet ,Bursa \nMehmet,Bursa\n", encoding="utf-8")

    okunan = dosyayi_oku(kaynak)
    temiz = veriyi_temizle(okunan)
    cikti = dosyayi_kaydet(temiz, kaynak)

    assert cikti.exists()
    assert cikti.name == "temiz_ornek.csv"
    sonuc = pd.read_csv(cikti, encoding="utf-8")
    assert len(sonuc) == 1
    assert sonuc.loc[0, "Ad"] == "Mehmet"
    assert sonuc.loc[0, "Sehir"] == "Bursa"


def test_excel_okuma_ve_kaydetme(tmp_path: Path):
    kaynak = tmp_path / "ornek.xlsx"
    df = pd.DataFrame({
        "Urun": [" Kalem ", "Kalem", "Defter  "],
        "Adet": [10, 10, 5],
    })
    df.to_excel(kaynak, index=False)

    okunan = dosyayi_oku(kaynak)
    temiz = veriyi_temizle(okunan)
    cikti = dosyayi_kaydet(temiz, kaynak)

    assert cikti.exists()
    assert cikti.name == "temiz_ornek.xlsx"
    sonuc = pd.read_excel(cikti)
    assert len(sonuc) == 2


def test_hatali_uzanti_ve_bos_dosya(tmp_path: Path, capsys):
    yanlis_dosya = tmp_path / "veri.txt"
    yanlis_dosya.write_text("merhaba", encoding="utf-8")
    otomasyonu_calistir(str(yanlis_dosya))
    cikti_yanlis = capsys.readouterr().out
    assert "Hata: Desteklenmeyen dosya uzantısı: .txt" in cikti_yanlis

    bos_dosya = tmp_path / "bos.csv"
    bos_dosya.write_text("", encoding="utf-8")
    otomasyonu_calistir(str(bos_dosya))
    cikti_bos = capsys.readouterr().out
    assert "Hata: Dosya boş veya okunabilir veri içermiyor." in cikti_bos