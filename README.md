# Kütüphane Yönetim Aracı
Python 9. hafta laboratuvar projesi. Üye, kitap ve ödünç kayıtlarını CSV dosyalarından okur; gecikme gününü ve TL cezasını hesaplar; konsol menüsü, komut satırı ve JSON raporu sunar.

## Gereksinimler
- Python 3.10 veya üzeri
- Testler için `pytest`

## CSV biçimleri
- `uyeler.csv`: `uye_id,ad_soyad,e_posta`
- `kitaplar.csv`: `kitap_id,kitap_adi,yazar,kategori`
- `oduncler.csv`: `odunc_id,uye_id,kitap_id,alis_tarihi,iade_tarihi`

Tarihler `YYYY-AA-GG` biçimindedir. `iade_tarihi` boşsa kitap hâlâ üyededir. Boş alanı veya geçersiz tarihi olan satırlar atlanır ve atlanan satır sayısı bildirilir.

## Ceza kuralı
- Gecikme günü = `max(0, (bugün - alış tarihi) - 14)`
- Ceza = `gecikme günü × 2,50 TL`
- Para hesaplamalarında `Decimal` kullanılır.

## Serbest ek özellik
Menüde kitap adına göre arama özelliği eklenmiştir. Arama, kitap adının tamamı yerine bir bölümünü yazarak da yapılabilir.

## Modüller
- `model.py`: Uye, Kitap, Odunc sınıfları
- `cekirdek.py`: saf gecikme ve ceza fonksiyonları
- `veri.py`: CSV okuma ve hatalı satırları atlama
- `rapor.py`: metin ve JSON raporları
- `menu.py`: etkileşimli menü
- `__main__.py`: argparse ve program başlangıcı
