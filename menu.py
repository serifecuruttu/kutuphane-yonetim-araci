from datetime import date
from pathlib import Path
from .model import Uye, Kitap, Odunc
from .rapor import geciken_kayitlari_bul, uye_cezasi_hesapla, metin_raporu
from .cekirdek import gecikme_gunu, ceza_hesapla


def menu_calistir(uyeler: list[Uye], kitaplar: list[Kitap],
                  oduncler: list[Odunc]) -> None:
    """Kullanıcı çıkış yapana kadar menüyü çalıştırır."""
    bugun = date.today()
    while True:
        print("\n===== KÜTÜPHANE YÖNETİM ARACI =====")
        print("1. Üyeleri listele")
        print("2. Kitapları listele")
        print("3. Geciken kitapları listele")
        print("4. Üyenin cezasını göster")
        print("5. Kitap adına göre ara")
        print("6. Genel raporu göster")
        print("0. Çıkış")
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            for uye in uyeler:
                print(uye.bilgi_goster())
        elif secim == "2":
            for kitap in kitaplar:
                print(kitap.bilgi_goster())
        elif secim == "3":
            gecikenler = geciken_kayitlari_bul(oduncler, bugun)
            if not gecikenler:
                print("Geciken kitap bulunmuyor.")
            for odunc in gecikenler:
                gun = gecikme_gunu(odunc.alis_tarihi, bugun)
                ceza = ceza_hesapla(odunc.alis_tarihi, bugun)
                print(f"{odunc.odunc_id} | Üye: {odunc.uye_id} | Kitap: {odunc.kitap_id} | {gun} gün | {ceza:.2f} TL")
        elif secim == "4":
            uye_id = input("Üye numarası (ör. U01): ").strip()
            uye = next((u for u in uyeler if u.uye_id == uye_id), None)
            if uye is None:
                print("Bu numarayla kayıtlı üye bulunamadı.")
            else:
                print(f"{uye.ad_soyad} toplam ceza: {uye_cezasi_hesapla(uye_id, oduncler, bugun):.2f} TL")
        elif secim == "5":
            aranan = input("Kitap adını girin: ").strip().casefold()
            bulunanlar = [k for k in kitaplar if aranan in k.kitap_adi.casefold()]
            if bulunanlar:
                for kitap in bulunanlar:
                    print(kitap.bilgi_goster())
            else:
                print("Aramanızla eşleşen kitap bulunamadı.")
        elif secim == "6":
            print(metin_raporu(uyeler, kitaplar, oduncler, bugun))
        elif secim == "0":
            print("Programdan çıkılıyor. İyi günler!")
            break
        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")
