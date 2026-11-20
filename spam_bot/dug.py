import argparse
import os
import random
import smtplib
from datetime import date
from email.message import EmailMessage
from email.utils import formataddr, formatdate, make_msgid
from html import escape
from pathlib import Path

BASE = Path(__file__).resolve().parent
PREDLOZAK = BASE / "templates" / "mail_template.html"
GIF = BASE.parent / "assets" / "emi_mail.gif"  # smanjena kopija (original: emi.gif)

POCETAK = date(2026, 11, 19)
RUCKOVA_OSNOVA = 6
KAVA_OSNOVA = 60

def ucitaj_env(putanja):
    """Učita KEY=VALUE parove iz .env datoteke (bez vanjskih paketa).
    Vrijednosti iz .env pregaze varijable postavljene u terminalu."""
    if not putanja.exists():
        return
    for linija in putanja.read_text(encoding="utf-8").splitlines():
        linija = linija.strip()
        if not linija or linija.startswith("#") or "=" not in linija:
            continue
        kljuc, _, vrijednost = linija.partition("=")
        vrijednost = vrijednost.strip().strip('"').strip("'")
        os.environ[kljuc.strip()] = vrijednost

ucitaj_env(BASE.parent / ".env")

# Vrijednosti dolaze iz .env datoteke u korijenu projekta (vidi .env.example):
#   SPAM_POSILJATELJ  - Gmail adresa s koje se šalje
#   SPAM_LOZINKA      - Gmail "App password" (ne obična lozinka)
#   SPAM_PRIMATELJI   - jedna ili više adresa odvojenih zarezom
#   SPAM_IME          - (neobavezno) ime pošiljatelja koje primatelj vidi
POSILJATELJ = os.environ.get("SPAM_POSILJATELJ", "")
LOZINKA = os.environ.get("SPAM_LOZINKA", "")
IME_POSILJATELJA = os.environ.get("SPAM_IME", "Mislav i Nikola")
PRIMATELJI = [a.strip() for a in os.environ.get("SPAM_PRIMATELJI", "").split(",") if a.strip()]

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

def izracunaj_dug():
    dana = (date.today() - POCETAK).days
    ruckova = RUCKOVA_OSNOVA + dana // 7
    kava = KAVA_OSNOVA + dana // 2
    return ruckova, kava, dana

def slozi_poruku():
    ruckova, kava, dana = izracunaj_dug()
    odjel = random.choice(ODJELI)
    zavrsna = random.choice(PORUKE)
    predmet = "Podsjetnik: ručkovi i kave 🍽️☕"
    tekst = (
        f"Pozdrav Emi!\n\n"
        f"Ovo je tvoj redoviti podsjetnik za ručkove i kave.\n\n"
        f"Trenutačno stanje:\n"
        f"  • Ručkovi: {ruckova}\n"
        f"  • Kave: {kava}\n\n"
        f"Brojimo već {dana} dana. Veselimo se zajedničkom ručku!\n\n"
        f"{zavrsna}\n\n"
        f"Odužiti se možeš kavom, ručkom ili iskrenom isprikom.\n\n"
        f"Lijep pozdrav,\n"
        f"{odjel}"
    )
    return predmet, tekst, odjel

def slozi_html(ruckova, kava, dana, odjel, zavrsna):
    html = PREDLOZAK.read_text(encoding="utf-8")
    zamjene = {
        "{{ODJEL}}": odjel,
        "{{RUCKOVI}}": str(ruckova),
        "{{KAVE}}": str(kava),
        "{{DANA}}": str(dana),
        "{{PORUKA}}": zavrsna,
        "{{GIF}}": "cid:emi",
    }
    for kljuc, vrijednost in zamjene.items():
        html = html.replace(kljuc, escape(vrijednost))
    return html

def posalji_mail(dry_run=False):
    predmet, tekst, odjel = slozi_poruku()
    ruckova, kava, dana = izracunaj_dug()
    zavrsna = next(p for p in PORUKE if p in tekst)

    poruka = EmailMessage()
    poruka["Subject"] = predmet
    poruka["From"] = formataddr((IME_POSILJATELJA, POSILJATELJ or "posiljatelj@example.com"))
    poruka["To"] = ", ".join(PRIMATELJI) or "primatelj@example.com"
    poruka["Date"] = formatdate(localtime=True)
    poruka["Message-ID"] = make_msgid(domain=(POSILJATELJ.split("@")[-1] or "localhost"))
    poruka.set_content(tekst)  # običan tekst kao rezerva
    poruka.add_alternative(
        slozi_html(ruckova, kava, dana, odjel, zavrsna), subtype="html"
    )
    poruka.get_payload()[1].add_related(
        GIF.read_bytes(), maintype="image", subtype="gif", cid="<emi>",
        disposition="inline", filename="emi.gif",
    )

    if dry_run:
        izlaz = BASE.parent / "out" / "dry_run.eml"
        izlaz.parent.mkdir(exist_ok=True)
        izlaz.write_bytes(bytes(poruka))
        print(f"Dry run: mail spremljen u {izlaz} (ništa nije poslano).")
        return

    if not (POSILJATELJ and LOZINKA and PRIMATELJI):
        raise SystemExit(
            "Postavi SPAM_POSILJATELJ, SPAM_LOZINKA i SPAM_PRIMATELJI u .env "
            "(vidi .env.example) ili pokreni s --dry-run."
        )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(POSILJATELJ, LOZINKA)
        server.send_message(poruka)
    print(f"Mail poslan: {POSILJATELJ} -> {', '.join(PRIMATELJI)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Šalje podsjetnik o dugu.")
    parser.add_argument("--dry-run", action="store_true",
                        help="složi mail i spremi ga u dry_run.eml umjesto slanja")
    posalji_mail(dry_run=parser.parse_args().dry_run)