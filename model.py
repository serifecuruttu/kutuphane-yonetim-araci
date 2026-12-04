from dataclasses import dataclass
from datetime import date
from decimal import Decimal


@dataclass
class Uye:
    """Kütüphane üyesini temsil eder."""
    uye_id: str
    ad_soyad: str
    e_posta: str

    def bilgi_goster(self) -> str:
        """Üye bilgilerini okunabilir metin olarak döndürür."""
        return f"{self.uye_id} - {self.ad_soyad} ({self.e_posta})"


@dataclass
class Kitap:
    """Kütüphanedeki bir kitabı temsil eder."""
    kitap_id: str
    kitap_adi: str
    yazar: str
    kategori: str

    def bilgi_goster(self) -> str:
        """Kitap bilgilerini okunabilir metin olarak döndürür."""
        return f"{self.kitap_id} - {self.kitap_adi} / {self.yazar}"


@dataclass
class Odunc:
    """Bir üyeye verilmiş kitabın ödünç kaydını temsil eder."""
    odunc_id: str
    uye_id: str
    kitap_id: str
    alis_tarihi: date
    iade_tarihi: date | None = None

    def aktif_mi(self) -> bool:
        """Kitap henüz iade edilmediyse True döndürür."""
        return self.iade_tarihi is None
