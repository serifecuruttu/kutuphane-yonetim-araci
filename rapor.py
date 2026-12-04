import json
from datetime import date
from decimal import Decimal
from pathlib import Path

from .cekirdek import ceza_hesapla, gecikme_gunu
from .model import Uye, Kitap, Odunc


def geciken_kayitlari_bul(oduncler: list[Odunc], bugun: date) -> list[Odunc]:
    """İade edilmemiş ve süresi geçmiş ödünç kayıtlarını döndürür."""
    return [odunc for odunc in oduncler
            if odunc.aktif_mi() and gecikme_gunu(odunc.alis_tarihi, bugun) > 0]


def uye_cezasi_hesapla(uye_id: str, oduncler: list[Odunc], bugun: date) -> Decimal:
    """Üyenin halen üzerinde bulunan kitaplardan doğan toplam cezasını hesaplar."""
    toplam = Decimal("0.00")
    for odunc in oduncler:
        if odunc.uye_id == uye_id and odunc.aktif_mi():
            toplam += ceza_hesapla(odunc.alis_tarihi, bugun)
    return toplam.quantize(Decimal("0.01"))


def metin_raporu(uyeler: list[Uye], kitaplar: list[Kitap],
                 oduncler: list[Odunc], bugun: date) -> str:
    """Genel kütüphane raporunu metin olarak oluşturur."""
    uye_map = {uye.uye_id: uye for uye in uyeler}
    kitap_map = {kitap.kitap_id: kitap for kitap in kitaplar}
    gecikenler = geciken_kayitlari_bul(oduncler, bugun)
    satirlar = [
        "KÜTÜPHANE YÖNETİM RAPORU",
        f"Rapor tarihi: {bugun.isoformat()}",
        f"Toplam üye: {len(uyeler)}",
        f"Toplam kitap: {len(kitaplar)}",
        f"Toplam ödünç kaydı: {len(oduncler)}",
        f"Geciken kitap sayısı: {len(gecikenler)}",
        "",
        "GECİKEN KİTAPLAR"
    ]
    if not gecikenler:
        satirlar.append("Geciken kitap bulunmuyor.")
    for odunc in gecikenler:
        uye = uye_map.get(odunc.uye_id)
        kitap = kitap_map.get(odunc.kitap_id)
        gun = gecikme_gunu(odunc.alis_tarihi, bugun)
        ceza = ceza_hesapla(odunc.alis_tarihi, bugun)
        satirlar.append(
            f"- {kitap.kitap_adi if kitap else odunc.kitap_id} | "
            f"{uye.ad_soyad if uye else odunc.uye_id} | "
            f"{gun} gün | {ceza:.2f} TL"
        )
    return "\n".join(satirlar)


def json_raporu_yaz(dosya_yolu: Path, uyeler: list[Uye], kitaplar: list[Kitap],
                    oduncler: list[Odunc], bugun: date) -> None:
    uye_map = {uye.uye_id: uye for uye in uyeler}
    kitap_map = {kitap.kitap_id: kitap for kitap in kitaplar}
    gecikenler = geciken_kayitlari_bul(oduncler, bugun)
    veri = {
        "rapor_tarihi": bugun.isoformat(),
        "toplam_uye": len(uyeler),
        "toplam_kitap": len(kitaplar),
        "toplam_odunc": len(oduncler),
        "geciken_kitap_sayisi": len(gecikenler),
        "gecikenler": [
            {
                "odunc_id": odunc.odunc_id,
                "uye_id": odunc.uye_id,
                "uye": uye_map[odunc.uye_id].ad_soyad if odunc.uye_id in uye_map else odunc.uye_id,
                "kitap_id": odunc.kitap_id,
                "kitap": kitap_map[odunc.kitap_id].kitap_adi if odunc.kitap_id in kitap_map else odunc.kitap_id,
                "alis_tarihi": odunc.alis_tarihi.isoformat(),
                "gecikme_gunu": gecikme_gunu(odunc.alis_tarihi, bugun),
                "ceza_tl": str(ceza_hesapla(odunc.alis_tarihi, bugun))
            } for odunc in gecikenler
        ]
    }
    dosya_yolu.parent.mkdir(parents=True, exist_ok=True)
    with dosya_yolu.open("w", encoding="utf-8") as dosya:
        json.dump(veri, dosya, ensure_ascii=False, indent=4)
