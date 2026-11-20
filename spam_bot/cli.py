"""Naredbeni redak: python3 -m spam_bot [--dry-run]"""
import argparse

from . import config, mailer
from .content import slozi_sadrzaj
from .debt import izracunaj_dug


def main() -> None:
    parser = argparse.ArgumentParser(description="Šalje podsjetnik o ručkovima i kavama.")
    parser.add_argument("--dry-run", action="store_true",
                        help="složi mail i spremi ga u out/dry_run.eml umjesto slanja")
    args = parser.parse_args()

    postavke = config.ucitaj_postavke()
    poruka = mailer.izgradi_poruku(postavke, slozi_sadrzaj(izracunaj_dug()))

    if args.dry_run:
        izlaz = mailer.spremi_eml(poruka)
        print(f"Dry run: mail spremljen u {izlaz} (ništa nije poslano).")
        return

    if not postavke.potpune():
        raise SystemExit(
            "Postavi SPAM_POSILJATELJ, SPAM_LOZINKA i SPAM_PRIMATELJI u .env "
            "(vidi .env.example) ili pokreni s --dry-run."
        )

    mailer.posalji(postavke, poruka)
    print(f"Mail poslan: {postavke.posiljatelj} -> {', '.join(postavke.primatelji)}")
