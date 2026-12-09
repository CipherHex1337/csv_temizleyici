# CSV ve Excel Veri Temizleme Otomasyonu

Yerel `.csv` ve `.xlsx` dosyalarını okuyup metin sütunlarındaki baş ve son boşlukları temizleyen, mükerrer satırları kaldıran, temizlenmiş veriyi yeni dosyaya kaydeden ve hata durumlarını anlaşılır mesajlarla raporlayan Python otomasyon aracı.

## Özellikler
- **Esnek Dosya Desteği:** `.csv` ve `.xlsx` uzantılı dosyaları okuma ve çıktıyı kaynak dosya adının başına `temiz_` ekleyerek kaydetme.
- **Kodlama Yönetimi:** CSV dosyalarında `utf-8-sig`, `utf-8` ve `cp1254` kodlamalarını sırayla deneyerek Türkçe karakter sorunlarını azaltma.
- **Veri Temizliği:** Metin sütunlarındaki uç boşlukları `.str.strip()` ile temizleme ve yinelenen satırları `.drop_duplicates()` ile kaldırma.
- **Özet Raporlama:** İşlem sonunda kaynak dosya adını, önceki/sonraki satır sayılarını, silinen tekrar satır sayısını ve çıktı dosyasının yolunu yazdırma.
- **Hata Yönetimi:** Olmayan dosya, desteklenmeyen uzantı, boş dosya veya açık Excel dosyası gibi durumlarda tek satırlık anlaşılır hata mesajı verme.
- **Otomatik Testler:** `pytest` ile temizleme mantığını, CSV/Excel okuma-kaydetme işlemlerini ve hata senaryolarını otomatik doğrulama.

## Proje Dosyaları
- `genel_temizleme.py`: Ana otomasyon betiği (`dosyayi_oku`, `veriyi_temizle`, `dosyayi_kaydet`, `otomasyonu_calistir`).
- `test_temizleme.py`: `pytest` otomatik test dosyası.
- `buyuk_test_olustur.py`: 1.200 satırlık örnek kirli `.csv` ve `.xlsx` test verisi üreten yardımcı betik.
- `requirements.txt`: Gerekli Python paketleri ve sürümleri.
- `eski_denemeler/`: İlk deneme dosyaları (`kontrol.py`, `oku.py`, `temizleme.py`).

## Kurulum

1. Proje klasörüne geçin ve sanal ortamı (`venv`) etkinleştirin:

```powershell
cd C:\Users\bengi\Desktop\csv_temizleyici
.\venv\Scripts\Activate.ps1
```

2. Gerekli kütüphaneleri kurun:

```powershell
pip install -r requirements.txt
```

## Kullanım Talimatı

1. `(venv)` aktifken ana programı çalıştırın:

```powershell
python genel_temizleme.py
```

2. Ekrandaki isteme temizlemek istediğiniz dosya adını veya yolunu yazıp `Enter` tuşuna basın (örneğin `musteriler.csv` veya `buyuk_musteri_listesi.xlsx`).
3. İşlem bittiğinde temizlenmiş dosya aynı klasörde `temiz_<dosya_adi>` adıyla oluşturulur.

## Otomatik Testleri Çalıştırma

Testleri çalıştırmak için terminalde şu komutu girin:

```powershell
pytest
```