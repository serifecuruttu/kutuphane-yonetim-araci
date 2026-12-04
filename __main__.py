import argparse
from datetime import date
from pathlib import Path
import sys

from .veri import tum_verileri_yukle, VeriHatasi
from .rapor import geciken_kayitlari_bul, uye_cezasi_hesapla, metin_raporu, json_raporu_yaz
from .cekirdek import gecikme_gunu, ceza_hesapla
from .menu import menu_calistir


def argumanlari_olustur() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Kütüphane Yönetim Aracı")
    parser.add_argument("--gecikenler", action="store_true", help="Geciken kitapları listeler.")
    parser.add_argument("--ceza", metavar="UYE_ID", help="Bir üyenin toplam cezasını gösterir.")
    parser.add_argument("--json", metavar="DOSYA", help="Genel raporu JSON dosyasına kaydeder.")
    parser.add_argument("--veri-klasoru", default="veri", help="CSV dosyalarının bulunduğu klasör.")
    return parser


def main() -> None:
    args = argumanlari_olustur().parse_args()
    try:
        uyeler, kitaplar, oduncler, atlanan = tum_verileri_yukle(Path(args.veri_klasoru))
    except VeriHatasi as hata:
        print(f"Veri hatası: {hata}", file=sys.stderr)
        raise SystemExit(1)

    if atlanan:
        print(f"Bilgi: {atlanan} bozuk/eksik CSV satırı atlandı.")

    bugun = date.today()
    if args.gecikenler:
        gecikenler = geciken_kayitlari_bul(oduncler, bugun)
        if not gecikenler:
            print("Geciken kitap bulunmuyor.")
        for odunc in gecikenler:
            gun = gecikme_gunu(odunc.alis_tarihi, bugun)
            ceza = ceza_hesapla(odunc.alis_tarihi, bugun)
            print(f"{odunc.odunc_id} | Üye: {odunc.uye_id} | Kitap: {odunc.kitap_id} | {gun} gün | {ceza:.2f} TL")
    elif args.ceza:
        uye = next((u for u in uyeler if u.uye_id == args.ceza), None)
        if uye is None:
            print(f"{args.ceza} numaralı üye bulunamadı.")
        else:
            ceza = uye_cezasi_hesapla(args.ceza, oduncler, bugun)
            print(f"{uye.ad_soyad} toplam ceza: {ceza:.2f} TL")
    elif args.json:
        print(metin_raporu(uyeler, kitaplar, oduncler, bugun))
        json_raporu_yaz(Path(args.json), uyeler, kitaplar, oduncler, bugun)
        print(f"\nJSON raporu kaydedildi: {args.json}")
    else:
        menu_calistir(uyeler, kitaplar, oduncler)


if __name__ == "__main__":
    main()
