"""Slaganje MIME poruke i slanje preko Gmail SMTP-a."""
import smtplib
from email.message import EmailMessage
from email.utils import formataddr, formatdate, make_msgid
from pathlib import Path

from . import config
from .config import Postavke
from .content import Sadrzaj


def izgradi_poruku(postavke: Postavke, sadrzaj: Sadrzaj) -> EmailMessage:
    posiljatelj = postavke.posiljatelj or "posiljatelj@example.com"
    poruka = EmailMessage()
    poruka["Subject"] = sadrzaj.predmet
    poruka["From"] = formataddr((postavke.ime_posiljatelja, posiljatelj))
    poruka["To"] = ", ".join(postavke.primatelji) or "primatelj@example.com"
    poruka["Date"] = formatdate(localtime=True)
    poruka["Message-ID"] = make_msgid(domain=posiljatelj.split("@")[-1])
    poruka.set_content(sadrzaj.tekst)  # običan tekst kao rezerva
    poruka.add_alternative(sadrzaj.html, subtype="html")
    poruka.get_payload()[1].add_related(
        config.GIF.read_bytes(), maintype="image", subtype="gif", cid="<emi>",
        disposition="inline", filename="emi.gif",
    )
    return poruka


def spremi_eml(poruka: EmailMessage) -> Path:
    izlaz = config.IZLAZ_DIR / "dry_run.eml"
    izlaz.parent.mkdir(exist_ok=True)
    izlaz.write_bytes(bytes(poruka))
    return izlaz


def posalji(postavke: Postavke, poruka: EmailMessage) -> None:
    with smtplib.SMTP_SSL(config.SMTP_HOST, config.SMTP_PORT) as server:
        server.login(postavke.posiljatelj, postavke.lozinka)
        server.send_message(poruka)
