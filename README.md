# Spam-Bot

Mala Python skripta koja kolegi šalje šaljive HTML mailove kao podsjetnik koliko ručkova i kava duguje. Dizajn maila napisan je kao React Email komponenta (Tailwind, paleta po uzoru na Shop MrBeast), a slanje ide preko Gmail SMTP-a.

## Mogućnosti

- HTML mail s brojačem ručkova i kava, nasumičnom porukom i nasumičnim "odjelom" kao potpisom
- Brojke se računaju iz datuma početka: ručak svakih 7 dana, kava svaka 2 dana
- GIF je ugrađen u mail (inline), uz običan tekst kao rezervnu verziju
- Postavke i lozinka u `.env` datoteci, nikad u kodu
- `--dry-run` sprema mail u `.eml` datoteku umjesto slanja

## Kako radi

```
email-template/emails/DugEmail.tsx  --npm run build-->  spam_bot/templates/mail_template.html
                                                                  |
                                       spam_bot (puni {{placeholdere}}, dodaje GIF)
                                                                  |
                                                         Gmail SMTP  -->  primatelj
```

Predložak se jednom izgradi u HTML s mjestima poput `{{RUCKOVI}}` i `{{KAVE}}`, a Python ih pri slanju popuni. Izgrađeni `spam_bot/templates/mail_template.html` je u repozitoriju, pa Node treba samo kad mijenjaš dizajn.

## Preduvjeti

- Python 3.9+
- Node.js 20+ (samo za izmjenu dizajna maila)
- Gmail račun s uključenom potvrdom u dva koraka i [App passwordom](https://myaccount.google.com/apppasswords)

> [!IMPORTANT]
> Obična Gmail lozinka ne radi. Treba ti 16-znamenkasta App password koju generiraš na Google računu.

## Pokretanje

1. Kopiraj primjer postavki i popuni ga:

   ```bash
   cp .env.example .env
   ```

   | Varijabla | Opis |
   | --- | --- |
   | `SPAM_POSILJATELJ` | Gmail adresa s koje se šalje |
   | `SPAM_LOZINKA` | Gmail App password |
   | `SPAM_PRIMATELJI` | Jedna ili više adresa, odvojene zarezom |
   | `SPAM_IME` | (neobavezno) ime pošiljatelja koje primatelj vidi |

2. Isprobaj bez slanja. Mail se sprema u `out/dry_run.eml`, otvori ga dvoklikom u Mail aplikaciji:

   ```bash
   python3 -m spam_bot --dry-run
   ```

3. Pošalji pravi mail:

   ```bash
   python3 -m spam_bot
   ```

   Skripta ispisuje `Mail poslan: pošiljatelj -> primatelji`.

> [!TIP]
> Prvo testiraj na vlastitu adresu. Vrijednosti iz `.env` datoteke pregaze varijable postavljene u terminalu.

## Izmjena dizajna maila

```bash
cd email-template
npm install
npm run dev     # pregled u pregledniku, port 3001 (ili sljedeći slobodan)
npm run build   # ponovno generira spam_bot/templates/mail_template.html
```

- Dizajn je u `email-template/emails/DugEmail.tsx`, a boje i fontovi u `email-template/theme.ts`.
- Nakon svake izmjene pokreni `npm run build`, inače se šalje stari predložak.
- Slike u pregledu poslužuju se iz `email-template/emails/static/`.

## Prilagodba

Što možeš promijeniti:

- `spam_bot/config.py`: `POCETAK`, `RUCKOVA_OSNOVA` i `KAVA_OSNOVA` (datum početka i početne brojke) te `GIF`, putanja do slike
- `spam_bot/content.py`: `PREDMET`, `ODJELI` i `PORUKE`, popisi iz kojih se nasumično bira potpis i završna poruka
- Slika: koristi se smanjena kopija `assets/emi_mail.gif` (240px, oko 430 KB) da mail ostane lagan

## Struktura projekta

```
spam_bot/             Python paket (pokreće se s python3 -m spam_bot)
  config.py           putanje, postavke iz .env, parametri duga
  debt.py             računanje stanja duga
  content.py          predmet, poruke, tekstualna i HTML verzija
  mailer.py           slaganje MIME poruke i slanje preko SMTP-a
  cli.py              naredbeni redak (--dry-run)
  templates/          generirani HTML predložak (ne uređuj ručno)
email-template/       React Email projekt (dizajn maila)
  emails/DugEmail.tsx komponenta
  theme.ts            Tailwind tema (boje, fontovi)
  build.tsx           renderira komponentu u HTML predložak
assets/               GIF-ovi (emi.gif original, emi_mail.gif smanjena kopija)
.env.example          primjer postavki
```

## Mail završava u spamu?

Autentifikacija (SPF, DKIM, DMARC) kod Gmaila prolazi sama, pa je uzrok obično sadržaj ili reputacija novog pošiljatelja.

- Primatelj neka klikne **Not spam**, doda pošiljatelja u kontakte i odgovori na mail.
- Izbjegavaj u tekstu riječi tipične za spam ("dug", "naplata", "opomena", "kamate").
- Gmail u mapi Spam ne prikazuje inline slike, pa se GIF vidi samo kao privitak dok se mail ne označi kao "Not spam".
- Točan uzrok vidi se u Gmailu: ⋮ → **Show original**.

> [!WARNING]
> `.env` sadrži lozinku i nikad se ne smije commitati. Već je u `.gitignore`. Ako lozinka procuri, obriši je na stranici App passwords i napravi novu.
