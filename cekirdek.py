"""Uygulamanın saf iş mantığı fonksiyonları."""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

GUNLUK_CEZA = Decimal("2.50")
GUN_LIMITI = 14


def gecikme_gunu(alis_tarihi: date, bugun: date, gun_limiti: int = GUN_LIMITI) -> int:
    """Ödünç alınan kitabın gecikme gününü hesaplar."""
    if gun_limiti < 0:
        raise ValueError("Gün limiti negatif olamaz.")
    if bugun < alis_tarihi:
        raise ValueError("Bugün, alış tarihinden önce olamaz.")
    return max(0, (bugun - alis_tarihi).days - gun_limiti)


def ceza_hesapla(alis_tarihi: date, bugun: date,
                  gun_limiti: int = GUN_LIMITI,
                  gunluk_ceza: Decimal = GUNLUK_CEZA) -> Decimal:
    """Gecikme cezasını Decimal kullanarak TL cinsinden hesaplar."""
    if gunluk_ceza < 0:
        raise ValueError("Günlük ceza negatif olamaz.")
    toplam = Decimal(gecikme_gunu(alis_tarihi, bugun, gun_limiti)) * gunluk_ceza
    return toplam.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
