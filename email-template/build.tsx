// Renderira DugEmail u ../Spam/mail_template.html s {{PLACEHOLDER}} mjestima
// koja dug.py popunjava pri slanju.
import { render } from "@react-email/render";
import { writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import DugEmail from "./emails/DugEmail";

const html = await render(
  <DugEmail
    odjel="{{ODJEL}}"
    ruckovi="{{RUCKOVI}}"
    kave="{{KAVE}}"
    dana="{{DANA}}"
    poruka="{{PORUKA}}"
    gif="{{GIF}}"
  />,
  { pretty: true },
);

const out = fileURLToPath(new URL("../spam_bot/templates/mail_template.html", import.meta.url));
await writeFile(out, html, "utf-8");
console.log(`Predložak spremljen: ${out}`);
