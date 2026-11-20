"""Računanje trenutnog stanja duga iz datuma početka."""
from dataclasses import dataclass
from datetime import date

from . import config


@dataclass(frozen=True)
class Dug:
    ruckova: int
    kava: int
    dana: int


def izracunaj_dug(danas: date | None = None) -> Dug:
    """Ručak se dodaje svakih 7 dana, a kava svaka 2 dana."""
    dana = ((danas or date.today()) - config.POCETAK).days
    return Dug(
        ruckova=config.RUCKOVA_OSNOVA + dana // 7,
        kava=config.KAVA_OSNOVA + dana // 2,
        dana=dana,
    )
