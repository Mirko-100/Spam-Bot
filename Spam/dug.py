import random
import smtplib
from datetime import date
from email.message import EmailMessage
from email.utils import formataddr

POCETAK = date(2026, 11, 19)
RUCKOVA_OSNOVA = 6
KAVA_OSNOVA = 60

POSILJATELJ = "mail"
LOZINKA = "lozinka"
PRIMATELJI = ["mail"]

ODJELI = [
    "Odjel za naplatu ručkova i kava",
    "Služba za kamate",
    "Ured za ručkove",
    "Sektor za kavu i kolače",
    "Odjel za prisilnu naplatu",
    "Ministarstvo ručkova",
    "Uprava za kavu",
    "Središnja služba za dugove",
    "Odjel za podsjetnike",
    "Agencija za naplatu potraživanja",
]

PORUKE = [
    "Dug ne nestaje sam od sebe. Veselimo se podmirenju obveza!",
    "Kamate teku i dok vi spavate.",
    "Ovo je posljednja opomena. Do sutrašnje opomene.",
    "Naš odjel vjeruje u vas. Naš odjel vjeruje i u kamate.",
    "Kava se sama neće platiti.",
    "Podmirenjem duga štedite sebi i nama puno vremena.",
    "Molimo vas da ručak ne shvaćate kao donaciju.",
    "Vaša obveza i dalje stoji na čekanju.",
    "Nije kasno za plaćanje. Još uvijek.",
    "Ručak je najbolji lijek za dug.",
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
    predmet = "Dnevni izvještaj o dugovanju"
    tekst = (
        f"Pozdrav!\n\n"
        f"Ovo je tvoj redoviti podsjetnik na financijske obveze.\n\n"
        f"Trenutačno stanje:\n"
        f"  • Ručkovi: {ruckova}\n"
        f"  • Kave: {kava}\n\n"
        f"{zavrsna}\n\n"
        f"Lijep pozdrav,\n"
        f"{odjel}"
    )
    return predmet, tekst, odjel

def posalji_mail():
    predmet, tekst, odjel = slozi_poruku()
    poruka = EmailMessage()
    poruka["Subject"] = predmet
    poruka["From"] = formataddr((odjel, POSILJATELJ))
    poruka["To"] = ", ".join(PRIMATELJI)
    poruka.set_content(tekst)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(POSILJATELJ, LOZINKA)
        server.send_message(poruka)
    print("Mail poslan.")

if __name__ == "__main__":
    posalji_mail()