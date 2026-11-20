import {
  Body,
  Column,
  Container,
  Head,
  Html,
  Img,
  Row,
  Section,
  Tailwind,
  Text,
} from "@react-email/components";
import { theme } from "../theme";

export interface DugEmailProps {
  odjel: string;
  ruckovi: string;
  kave: string;
  dana: string;
  poruka: string;
  gif: string;
}

// Tvrda crna sjena kao na Shop MrBeast naslovima
const shadow = "[text-shadow:3px_3px_0_#000]";

function StatCard({
  bg,
  label,
  value,
  emoji,
}: {
  bg: string;
  label: string;
  value: string;
  emoji: string;
}) {
  return (
    <Section
      className={`${bg} rounded-lg border-2 border-solid border-ink px-3 py-5 text-center`}
    >
      <Text
        className={`m-0 font-display text-[72px] leading-[1] uppercase text-paper ${shadow}`}
      >
        {value}
        <span className="pl-3 align-middle text-[64px] leading-none [text-shadow:none]">
          {emoji}
        </span>
      </Text>
      <Text className="m-0 mt-2 font-display text-[22px] uppercase tracking-wide text-ink">
        {label}
      </Text>
    </Section>
  );
}

export default function DugEmail({
  odjel,
  ruckovi,
  kave,
  dana,
  poruka,
  gif,
}: DugEmailProps) {
  return (
    <Html lang="hr">
      <Head>
        <title>Podsjetnik: ručkovi i kave</title>
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;600;700&subset=latin-ext&display=swap"
        />
      </Head>
      <Tailwind config={theme}>
        <Body className="m-0 bg-paper font-sans">
          <Container className="mx-auto max-w-[640px] px-3 py-4">
            {/* Hero */}
            <Section className="rounded-lg border-2 border-solid border-ink bg-pink px-6 py-8 mobile:px-4 text-center">
              <Text className="m-0">
                <span className="inline-block -rotate-3 rounded-md border-2 border-solid border-ink bg-purple px-3 py-1 font-display text-[16px] uppercase text-paper">
                  Dnevni podsjetnik
                </span>
              </Text>
              <Text
                className={`m-0 mt-3 font-display text-[84px] mobile:text-[56px] leading-[1] uppercase text-paper ${shadow}`}
              >
                Kave i ručkovi
              </Text>
              <Text className="m-0 mt-3 text-[14px] leading-[1.5] font-semibold text-ink">
                Pozdrav Emi! Ovo je tvoj redoviti podsjetnik za ručkove i kave.
              </Text>
            </Section>

            <Section className="h-3" />

            {/* GIF + brojke */}
            <Row>
              <Column className="w-[56%] align-top pr-1.5 mobile:block mobile:w-full mobile:pr-0 mobile:pb-3">
                <Section className="rounded-lg border-2 border-solid border-ink bg-gold p-2 text-center">
                  <Img
                    src={gif}
                    alt="Emi"
                    width={240}
                    className="mx-auto h-auto max-w-full rounded-md border-2 border-solid border-ink"
                  />
                  <Text className="m-0 mt-2 font-display text-[18px] uppercase tracking-wide text-ink">
                    Tvoj omiljeni inspektor
                  </Text>
                </Section>
              </Column>
              <Column className="w-[44%] align-top pl-1.5 mobile:block mobile:w-full mobile:pl-0">
                <StatCard bg="bg-yellow" emoji="🍽️" label="Ručkovi" value={ruckovi} />
                <Section className="h-3" />
                <StatCard bg="bg-blue" emoji="☕" label="Kave" value={kave} />
              </Column>
            </Row>

            <Section className="h-3" />

            {/* Poruka */}
            <Section className="rounded-lg border-2 border-solid border-ink bg-purple px-6 py-6 text-center">
              <Text className="m-0 font-display text-[26px] leading-[1.25] uppercase text-paper [text-shadow:2px_2px_0_#000]">
                {poruka}
              </Text>
            </Section>

            <Section className="h-3" />

            {/* CTA */}
            <Section className="mt-3 text-center">
              <span className="inline-block rounded-lg border-2 border-solid border-ink border-b-[6px] bg-yellow px-8 py-3 font-display text-[28px] uppercase tracking-wide text-ink">
                Vrijeme za ručak 🍽️
              </span>
              <Text className="m-0 mt-3 text-[12px] text-ink">
                Brojimo već {dana} dana. Veselimo se zajedničkom ručku!
              </Text>
            </Section>

            <Section className="h-3" />

            {/* Podnožje */}
            <Section className="rounded-lg bg-ink px-6 py-5 text-center">
              <Text className="m-0 font-display text-[18px] uppercase tracking-wide text-yellow">
                {odjel}
              </Text>
              <Text className="m-0 mt-2 text-[11px] leading-[1.6] text-paper">
                Ova poruka generirana je automatski i potpuno je ozbiljna.
                <br />
                Odužiti se možeš kavom, ručkom ili iskrenom isprikom.
              </Text>
            </Section>
          </Container>
        </Body>
      </Tailwind>
    </Html>
  );
}

DugEmail.PreviewProps = {
  odjel: "Odjel za kave i ručkove",
  ruckovi: "6",
  kave: "61",
  dana: "1",
  poruka: "Kava se sama neće platiti.",
  gif: "/static/emi.gif",
} satisfies DugEmailProps;
