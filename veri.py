import csv
from datetime import date
from pathlib import Path
from typing import TypeVar, Callable

from .model import Uye, Kitap, Odunc

T = TypeVar("T")


class VeriHatasi(Exception):
    """Veri dosyası veya başlıklarıyla ilgili anlamlı hata."""


def _csv_satirlari(dosya_yolu: Path, beklenen_basliklar: set[str]) -> list[dict[str, str]]:
    """CSV dosyasını kontrol ederek satırlarını sözlük listesi olarak döndürür."""
    if not dosya_yolu.exists():
        raise VeriHatasi(f"Dosya bulunamadı: {dosya_yolu}")
    try:
        with dosya_yolu.open("r", encoding="utf-8-sig", newline="") as dosya:
            okuyucu = csv.DictReader(dosya)
            basliklar = set(okuyucu.fieldnames or [])
            if not beklenen_basliklar.issubset(basliklar):
                eksik = ", ".join(sorted(beklenen_basliklar - basliklar))
                raise VeriHatasi(f"{dosya_yolu.name} başlıkları hatalı. Eksik: {eksik}")
            return list(okuyucu)
    except UnicodeDecodeError as hata:
        raise VeriHatasi(f"{dosya_yolu.name} UTF-8 biçiminde okunamadı.") from hata
    except csv.Error as hata:
        raise VeriHatasi(f"{dosya_yolu.name} okunurken CSV hatası oluştu: {hata}") from hata


def _tarih_oku(deger: str) -> date:
    """YYYY-AA-GG biçimindeki tarihi date nesnesine dönüştürür."""
    return date.fromisoformat(deger.strip())


def uyeleri_yukle(dosya_yolu: Path) -> tuple[list[Uye], int]:
    satirlar = _csv_satirlari(dosya_yolu, {"uye_id", "ad_soyad", "e_posta"})
    kayitlar: list[Uye] = []
    atlanan = 0
    for satir in satirlar:
        try:
            uye_id = (satir.get("uye_id") or "").strip()
            ad = (satir.get("ad_soyad") or "").strip()
            e_posta = (satir.get("e_posta") or "").strip()
            if not all((uye_id, ad, e_posta)):
                raise ValueError("Boş alan")
            kayitlar.append(Uye(uye_id, ad, e_posta))
        except (ValueError, AttributeError):
            atlanan += 1
    return kayitlar, atlanan


def kitaplari_yukle(dosya_yolu: Path) -> tuple[list[Kitap], int]:
    """Kitapları CSV'den yükler; hatalı satır sayısını da döndürür."""
    satirlar = _csv_satirlari(dosya_yolu, {"kitap_id", "kitap_adi", "yazar", "kategori"})
    kayitlar: list[Kitap] = []
    atlanan = 0
    for satir in satirlar:
        try:
            alanlar = [(satir.get(alan) or "").strip()
                       for alan in ("kitap_id", "kitap_adi", "yazar", "kategori")]
            if not all(alanlar):
                raise ValueError("Boş alan")
            kayitlar.append(Kitap(*alanlar))
        except (ValueError, AttributeError):
            atlanan += 1
    return kayitlar, atlanan


def oduncleri_yukle(dosya_yolu: Path) -> tuple[list[Odunc], int]:
    """Ödünç kayıtlarını yükler; hatalı tarih ve boş alanları atlar."""
    satirlar = _csv_satirlari(
        dosya_yolu, {"odunc_id", "uye_id", "kitap_id", "alis_tarihi", "iade_tarihi"}
    )
    kayitlar: list[Odunc] = []
    atlanan = 0
    for satir in satirlar:
        try:
            odunc_id = (satir.get("odunc_id") or "").strip()
            uye_id = (satir.get("uye_id") or "").strip()
            kitap_id = (satir.get("kitap_id") or "").strip()
            alis = _tarih_oku(satir.get("alis_tarihi") or "")
            iade_metni = (satir.get("iade_tarihi") or "").strip()
            iade = _tarih_oku(iade_metni) if iade_metni else None
            if not all((odunc_id, uye_id, kitap_id)):
                raise ValueError("Boş alan")
            if iade is not None and iade < alis:
                raise ValueError("İade tarihi alış tarihinden önce")
            kayitlar.append(Odunc(odunc_id, uye_id, kitap_id, alis, iade))
        except (ValueError, TypeError, AttributeError):
            atlanan += 1
    return kayitlar, atlanan


def tum_verileri_yukle(klasor: Path) -> tuple[list[Uye], list[Kitap], list[Odunc], int]:
    """Üye, kitap ve ödünç verilerini tek seferde yükler."""
    uyeler, u_atlanan = uyeleri_yukle(klasor / "uyeler.csv")
    kitaplar, k_atlanan = kitaplari_yukle(klasor / "kitaplar.csv")
    oduncler, o_atlanan = oduncleri_yukle(klasor / "oduncler.csv")
    return uyeler, kitaplar, oduncler, u_atlanan + k_atlanan + o_atlanan
