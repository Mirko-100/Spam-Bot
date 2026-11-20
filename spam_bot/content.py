"""Tekstovi maila: predmet, nasumični odjel i poruka te tekstualna i HTML verzija."""
import random
from dataclasses import dataclass
from html import escape

from . import config
from .debt import Dug

PREDMET = "Podsjetnik: ručkovi i kave 🍽️☕"

ODJELI = [
    "Odjel za kave i ručkove",
    "Služba za podsjetnike",
    "Ured za ručkove",
    "Sektor za kavu i kolače",
    "Odjel za dobro društvo",
    "Ministarstvo ručkova",
    "Uprava za kavu",
    "Središnja služba za kave",
    "Odjel za podsjetnike",
    "Agencija za zajedničke ručkove",
]

PORUKE = [
    "Ručak se sam neće pojesti. Kava se sama neće popiti.",
    "Čekamo te na kavi. Strpljivo, ali s nadom.",
    "Naš odjel vjeruje u tebe. I u dobar ručak.",
    "Kava se sama neće platiti.",
    "Zajednička kava uljepšava svaki dan.",
    "Molimo te da ručak ne shvaćaš kao donaciju.",
    "Tvoj red i dalje stoji na čekanju.",
    "Nije kasno za ručak. Još uvijek.",
    "Ručak je najbolji lijek za svaki dan.",
    "Brojke rastu, a kave čekaju.",
]


@dataclass(frozen=True)
class Sadrzaj:
    predmet: str
    tekst: str
    html: str


def slozi_sadrzaj(dug: Dug) -> Sadrzaj:
    odjel = random.choice(ODJELI)
    poruka = random.choice(PORUKE)
    return Sadrzaj(
        predmet=PREDMET,
        tekst=_tekst(dug, odjel, poruka),
        html=_html(dug, odjel, poruka),
    )


def _tekst(dug: Dug, odjel: str, poruka: str) -> str:
    return (
        f"Pozdrav Emi!\n\n"
        f"Ovo je tvoj redoviti podsjetnik za ručkove i kave.\n\n"
        f"Trenutačno stanje:\n"
        f"  • Ručkovi: {dug.ruckova}\n"
        f"  • Kave: {dug.kava}\n\n"
        f"Brojimo već {dug.dana} dana. Veselimo se zajedničkom ručku!\n\n"
        f"{poruka}\n\n"
        f"Odužiti se možeš kavom, ručkom ili iskrenom isprikom.\n\n"
        f"Lijep pozdrav,\n"
        f"{odjel}"
    )


def _html(dug: Dug, odjel: str, poruka: str) -> str:
    """Popuni {{PLACEHOLDER}} mjesta u predlošku (vidi email-template/)."""
    html = config.PREDLOZAK.read_text(encoding="utf-8")
    zamjene = {
        "{{ODJEL}}": odjel,
        "{{RUCKOVI}}": str(dug.ruckova),
        "{{KAVE}}": str(dug.kava),
        "{{DANA}}": str(dug.dana),
        "{{PORUKA}}": poruka,
        "{{GIF}}": "cid:emi",
    }
    for kljuc, vrijednost in zamjene.items():
        html = html.replace(kljuc, escape(vrijednost))
    return html
