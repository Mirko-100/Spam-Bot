"""Putanje, postavke iz .env datoteke i parametri računanja duga."""
import os
from dataclasses import dataclass
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREDLOZAK = Path(__file__).resolve().parent / "templates" / "mail_template.html"
GIF = ROOT / "assets" / "emi_mail.gif"  # smanjena kopija (original: emi.gif)
IZLAZ_DIR = ROOT / "out"

# Parametri računanja duga (vidi debt.py)
POCETAK = date(2026, 11, 19)
RUCKOVA_OSNOVA = 6
KAVA_OSNOVA = 60

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465


@dataclass(frozen=True)
class Postavke:
    posiljatelj: str
    lozinka: str
    primatelji: list[str]
    ime_posiljatelja: str

    def potpune(self) -> bool:
        return bool(self.posiljatelj and self.lozinka and self.primatelji)


def ucitaj_env(putanja: Path) -> None:
    """Učita KEY=VALUE parove iz .env datoteke (bez vanjskih paketa).
    Vrijednosti iz .env pregaze varijable postavljene u terminalu."""
    if not putanja.exists():
        return
    for linija in putanja.read_text(encoding="utf-8").splitlines():
        linija = linija.strip()
        if not linija or linija.startswith("#") or "=" not in linija:
            continue
        kljuc, _, vrijednost = linija.partition("=")
        os.environ[kljuc.strip()] = vrijednost.strip().strip('"').strip("'")


def ucitaj_postavke() -> Postavke:
    """Postavke iz .env (vidi .env.example):
    SPAM_POSILJATELJ, SPAM_LOZINKA, SPAM_PRIMATELJI, SPAM_IME (neobavezno)."""
    ucitaj_env(ROOT / ".env")
    primatelji = os.environ.get("SPAM_PRIMATELJI", "")
    return Postavke(
        posiljatelj=os.environ.get("SPAM_POSILJATELJ", ""),
        lozinka=os.environ.get("SPAM_LOZINKA", ""),
        primatelji=[a.strip() for a in primatelji.split(",") if a.strip()],
        ime_posiljatelja=os.environ.get("SPAM_IME", "Mislav i Nikola"),
    )
