from datetime import date
from decimal import Decimal
import pytest

from kutuphane.cekirdek import gecikme_gunu, ceza_hesapla


@pytest.mark.parametrize(
    "alis, bugun, beklenen",
    [
        (date(2026, 1, 1), date(2026, 1, 10), 0),
        (date(2026, 1, 1), date(2026, 1, 15), 0),
        (date(2026, 1, 1), date(2026, 1, 16), 1),
        (date(2026, 1, 1), date(2026, 1, 20), 5),
    ],
)
def test_gecikme_gunu(alis: date, bugun: date, beklenen: int) -> None:
    """Farklı tarihler için gecikme gününü doğrular."""
    assert gecikme_gunu(alis, bugun) == beklenen


def test_ceza_hesapla() -> None:
    """Gecikme cezasının Decimal ve iki basamak olduğunu doğrular."""
    assert ceza_hesapla(date(2026, 1, 1), date(2026, 1, 20)) == Decimal("12.50")


def test_gecikme_yoksa_ceza_sifir() -> None:
    """Süresi dolmamış ödünçte cezanın sıfır olduğunu doğrular."""
    assert ceza_hesapla(date(2026, 1, 1), date(2026, 1, 10)) == Decimal("0.00")


def test_gecmis_tarih_hatasi() -> None:
    """Alış tarihinden önceki bugünün hata verdiğini doğrular."""
    with pytest.raises(ValueError):
        gecikme_gunu(date(2026, 1, 10), date(2026, 1, 9))


def test_negatif_gun_limiti_hatasi() -> None:
    """Negatif gün limitinin kabul edilmediğini doğrular."""
    with pytest.raises(ValueError):
        gecikme_gunu(date(2026, 1, 1), date(2026, 1, 20), -1)
