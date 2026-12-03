#!/usr/bin/env python3
"""Render the 3 December 2026 world-news atlas entry (build-time only, PIL)."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (9, 26, 46)
CARD = (17, 42, 70)
CARD2 = (13, 35, 60)
LINE = (43, 79, 112)
INK = (240, 244, 248)
MUT = (168, 190, 211)
AMBER = (245, 176, 65)
TEAL = (64, 199, 186)
CORAL = (244, 110, 88)
SKY = (96, 165, 250)
LILAC = (183, 148, 246)
F = "/usr/share/fonts/truetype/liberation/"
FB = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(name, size)


SERIF = FB + "DejaVuSerif-Bold.ttf"
BOLD = F + "LiberationSans-Bold.ttf"
REG = F + "LiberationSans-Regular.ttf"
ITAL = F + "LiberationSans-Italic.ttf"

# (place/source tag, headline, deck) -- all events of Thursday 3 Dec 2026
COL_A = [
    ("KYIV, UKRAINE · BBC", "Russian strike hits Kyiv shopping centre, killing four",
     "Third straight day of daytime attacks on the capital; at least 33 civilians dead in three days."),
    ("STRAIT OF HORMUZ · REUTERS", "Tanker explodes on sea mine leaving Hormuz, Iran says",
     "IRGC says the ship burned on the southern route under US air cover as the blockade continues."),
    ("GAZA · AL JAZEERA", "Floods swamp 20,000 tents; two children drown",
     "Heavy rain flooded shelters and hospitals; aid groups say curbs limit relief for the displaced."),
    ("JERUSALEM, ISRAEL · REUTERS", "Eisenkot back on track to form a government",
     "Bennett's six allies broke with him to negotiate directly; coalition deadline is 6 December."),
    ("RIYADH, SAUDI ARABIA · AP", "Houthi strike wounds four in Riyadh, kills Syrian officers",
     "Missile debris injured four in the capital; four Syrian naval officers died at a Saudi base."),
    ("OSLO, NORWAY · BBC", "Norway ousts Nobel Peace Prize committee chair",
     "Jorgen Watne Frydnes was not renominated, a first in the prize's 125-year history."),
    ("PARIS, FRANCE · REUTERS", "Denmark and France sign nuclear deterrence pact",
     "Frederiksen and Macron agreed closer cooperation against Russian sabotage."),
    ("BERLIN, GERMANY · REUTERS", "Germany summons Russian ambassador over embassy damage",
     "Berlin protested the Kyiv strike that damaged its embassy on Wednesday."),
    ("MADRID, SPAIN · EFE", "PP and Vox open talks to form Spain's government",
     "Feijoo and Abascal met after the Socialists lost last weekend's election; cabinet role undecided."),
    ("KIRYAT GAT, ISRAEL · AP", "Gaza force: up to 500 troops to deploy within 60 days",
     "The US general heading the international force gave its first concrete deployment timeline."),
    ("LONDON, UK · BBC", "UK to ban ransom payments by hospitals and schools",
     "Councils, power stations and train firms would also be barred from paying hacker ransoms."),
]
COL_B = [
    ("WASHINGTON / CHINA · REUTERS", "Nvidia chief admits chips were smuggled to China",
     "Jensen Huang told the Senate Banking Committee he believes some chips reached China illegally."),
    ("KATHMANDU, NEPAL · BBC", "Nepal declares 3,915 flood-missing people dead",
     "August glacial-flood toll rises to 5,366; families can finally obtain death certificates."),
    ("NEW DELHI, INDIA · BBC", "India votes to expand parliament from 550 to 850 seats",
     "Upper house passed delimitation and women's-reservation bills 177-65; states must now ratify."),
    ("PAPUA, INDONESIA · REUTERS", "Papua riot death toll rises to 10, officials say",
     "Unrest followed the independence-declaration anniversary; troops deployed to restore order."),
    ("TIANJIN, CHINA · AP", "Kim Jong Un ends first state visit to China",
     "Kim toured Tianjin after talks with Xi Jinping; the pair agreed to deepen cooperation."),
    ("BALI, INDONESIA · INVESTORTRUST", "New Asia Forum opens in Bali chasing $30bn in deals",
     "Over 1,000 leaders and 100 speakers; Danantara co-invests alongside BlackRock and KKR."),
    ("HONG KONG · AFP", "Hong Kong logs hottest December day on record",
     "28.9C at 2:30pm, the highest December reading since records began in 1884."),
    ("PORT MORESBY, PNG · ABC", "Papua New Guinea rejects Bougainville independence vote",
     "Parliament refused to ratify the 2019 referendum; Marape proposed 15 years of self-government."),
    ("PARIS / UNESCO · AFP", "UNESCO lists Chinese cuisine and Palestinian bread",
     "Noodle and tofu skills, bread-making and North Korean taekwondo joined the heritage list."),
    ("TOKYO, JAPAN · BBC", "Robot solves Rubik's Cube in 0.081 seconds",
     "Mitsubishi Electric's machine set a new world record, faster than a blink of an eye."),
    ("BEIJING, CHINA · BBC SPORT", "Swimming world records fall in Beijing",
     "Pallister set a second record in two days; Coetze went under 48 seconds in the backstroke."),
]
COL_C = [
    ("WASHINGTON, USA · BBC", "Supreme Court weighs bans on AR-15-style rifles",
     "Justices heard arguments on state assault-weapon bans; the conservative majority looked sceptical."),
    ("NEW YORK, USA · REUTERS", "Bitcoin tumbles as encryption scare hits crypto",
     "Tech giants urged stronger encryption after an NSA warning; crypto value fell below $2 trillion."),
    ("WASHINGTON, USA · AP", "Senate unanimously passes Epstein files bill",
     "The transparency act lets victims sue to force releases; it now goes to President Trump."),
    ("PORT-AU-PRINCE, HAITI · AP", "Haitian forces retake power plant from gangs",
     "Backed by some 2,500 Salvadoran troops, forces regained facilities and a hospital reopened."),
    ("SAN SALVADOR, EL SALVADOR · AP", "Mass trial of 500 Barrio 18 suspects begins",
     "One trial covers nearly 15,000 alleged crimes, including bombings and police killings."),
    ("BUENOS AIRES, ARGENTINA · UCA", "Argentina poverty rose to 43.4% in third quarter",
     "Extreme poverty also climbed as the peso fell for a month and the central bank intervened."),
    ("CARACAS, VENEZUELA · NTN24", "Edmundo Gonzalez returns from exile to Venezuela",
     "The opposition leader flew from Madrid after more than a year abroad, landing Thursday evening."),
    ("MEXICO CITY, MEXICO · REUTERS", "Mexico in talks with Russia over recruited citizens",
     "Sheinbaum said 80+ men were lured by fake job ads to fight in the Ukraine war."),
    ("OTTAWA, CANADA · BBC", "Canada warns sites may go offline after AI cyberattack",
     "Nearly 125,000 files were breached from a government web system, Ottawa said."),
    ("AUSTIN, USA · CNBC", "Tesla and SpaceX in merger talks, report says",
     "The Musk-led firms aim to agree a merger by Christmas despite shareholder opposition."),
    ("NEW YORK, USA · AP", "Baseball owners lock out players over salary cap",
     "MLB talks on a new labour deal failed; the previous agreement has expired."),
]
COL_D = [
    ("GENEVA, SWITZERLAND · UN/WMO", "Strongest El Nino on record to peak soon, UN warns",
     "Strongest since 1950; November averaged over 2.05C above pre-industrial levels."),
    ("DAKAR, SENEGAL · BBC", "More than 100 feared dead on migrant boat",
     "About 395 people left Senegal and 171 survived; the boat ran aground off Mauritania."),
    ("KHARTOUM, SUDAN · REUTERS", "UAE withdraws from Sudan peace Quad",
     "The Emirates left the US-led four-nation group; Sudan welcomed the exit."),
    ("KINSHASA, DR CONGO · AL JAZEERA", "Congo starts human trial of Ebola vaccine",
     "Trials began during an ongoing outbreak; efficacy of the new vaccine is not yet known."),
    ("TURKANA, KENYA · AFP", "Kenya begins commercial oil production",
     "President Ruto launched output targeting 20,000 barrels a day; Kenya joins oil producers."),
    ("RABAT, MOROCCO · CAF", "Hakimi and Chawinga named African Players of the Year",
     "Morocco's Achraf Hakimi kept his title; Malawi's Temwa Chawinga won the women's award."),
    ("ROME, ITALY · FAO", "Food output up 62% since 2000, yet 645m go hungry",
     "FAO said farm production rose sharply from 2000 to 2024 while hunger persisted."),
    ("VATICAN CITY · AP", "Vatican finds 'exploding' abuse caseload in orders",
     "The child-protection commission counted 24,000 reports in 2025 and demanded reform."),
    ("DARMSTADT, GERMANY · ESA", "Gaia data reveal billions of stars, nearby black hole",
     "The star map found dormant black holes, including the nearest to Earth, and new planets."),
    ("LONDON, UK · GUARDIAN", "NHS to offer AI test predicting heart attacks",
     "The scan spots artery inflammation and could flag risk a decade ahead, saving thousands."),
    ("TOKYO, JAPAN · REUTERS", "Yen weak near 160 per dollar; US yields above 5%",
     "Yen traded at 160.87; Japan and the US agreed to keep coordinating on currency markets."),
]
COLUMNS = [
    ("EUROPE & MIDDLE EAST", CORAL, COL_A),
    ("ASIA-PACIFIC", TEAL, COL_B),
    ("THE AMERICAS", AMBER, COL_C),
    ("AFRICA · PLANET · SCIENCE", LILAC, COL_D),
]
assert sum(len(c[2]) for c in COLUMNS) == 44


def wrap(draw, text, fnt, width, max_lines):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines


# rough continent blobs (cx, cy, rx, ry) in a 300x84 map box, atlas-dot style
BLOBS = [
    (42, 26, 40, 17), (58, 58, 20, 20), (128, 22, 26, 13), (140, 52, 24, 24),
    (188, 24, 58, 18), (205, 52, 30, 16), (262, 66, 26, 13), (96, 14, 16, 8),
]


def dotted_map(draw, x0, y0):
    for gy in range(0, 84, 6):
        for gx in range(0, 300, 6):
            inside = any(((gx - cx) / rx) ** 2 + ((gy - cy) / ry) ** 2 < 1
                         for cx, cy, rx, ry in BLOBS)
            if inside:
                draw.ellipse([x0 + gx, y0 + gy, x0 + gx + 3, y0 + gy + 3],
                             fill=(110, 170, 220))
    pins = [(52, 30), (140, 46), (205, 34), (258, 62), (66, 62), (128, 24)]
    for i, (px, py) in enumerate(pins):
        draw.ellipse([x0 + px - 4, y0 + py - 4, x0 + px + 4, y0 + py + 4],
                     fill=AMBER, outline=BG, width=1)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # graticule: faint latitude/longitude lines across the whole atlas page
    for gx in range(0, W + 1, 128):
        d.line([(gx, 0), (gx, H)], fill=(16, 40, 66), width=1)
    for gy in range(0, H + 1, 128):
        d.line([(0, gy), (W, gy)], fill=(16, 40, 66), width=1)

    # masthead
    d.rectangle([0, 0, W, 98], fill=(7, 20, 38))
    d.rectangle([0, 98, W, 102], fill=AMBER)
    d.text((18, 10), "THE WORLD ATLAS  ·  ONE DAY, MAPPED", font=font(BOLD, 15), fill=AMBER)
    d.text((16, 30), "THURSDAY 3 DECEMBER 2026", font=font(SERIF, 40), fill=INK)
    d.text((18, 76), "44 STORIES  ·  6 CONTINENTS  ·  EVERY STORY DATED 3 DEC",
           font=font(BOLD, 14), fill=TEAL)
    dotted_map(d, 700, 8)

    # date-check strip
    d.rectangle([14, 110, W - 14, 146], fill=(58, 42, 10), outline=AMBER, width=1)
    d.text((22, 115), "DATE CHECK — 3 DEC ONLY.", font=font(BOLD, 14), fill=AMBER)
    d.text((22, 131), "Excluded as 2 Dec news: Warren Buffett's death at 96  ·  "
           "Zelenskyy's air-defence appeal  ·  US sanctions on UBL's UAE branches",
           font=font(REG, 12), fill=(246, 226, 190))

    # four atlas columns of eleven numbered cards
    top, col_w, gap_x, card_h, gap_y = 150, 243, 8, 70, 4
    tag_f, head_f, deck_f = font(BOLD, 9), font(BOLD, 13), font(REG, 10)
    for ci, (title, accent, stories) in enumerate(COLUMNS):
        x = 14 + ci * (col_w + gap_x)
        d.rectangle([x, top, x + col_w, top + 20], fill=accent)
        tw = d.textlength(title, font=font(BOLD, 13))
        d.text((x + (col_w - tw) / 2, top + 3), title, font=font(BOLD, 13), fill=(10, 18, 30))
        for ri, (tag, head, deck) in enumerate(stories):
            y = top + 24 + ri * (card_h + gap_y)
            fill = CARD if ri % 2 == 0 else CARD2
            d.rectangle([x, y, x + col_w, y + card_h], fill=fill, outline=LINE, width=1)
            d.rectangle([x, y, x + 4, y + card_h], fill=accent)
            num = ci * 11 + ri + 1
            d.ellipse([x + 8, y + 5, x + 28, y + 25], fill=accent)
            ns = str(num)
            nw = d.textlength(ns, font=font(BOLD, 11))
            d.text((x + 18 - nw / 2, y + 8), ns, font=font(BOLD, 11), fill=(10, 18, 30))
            d.text((x + 33, y + 7), tag, font=tag_f, fill=accent)
            hy = y + 18
            for line in wrap(d, head, head_f, col_w - 16, 2):
                d.text((x + 9, hy), line, font=head_f, fill=INK)
                hy += 14
            for line in wrap(d, deck, deck_f, col_w - 16, 2):
                if hy + 10 <= y + card_h - 1:
                    d.text((x + 9, hy + 1), line, font=deck_f, fill=MUT)
                hy += 11

    # footer: verification + sources
    fy = top + 24 + 11 * (card_h + gap_y) + 2
    d.line([(14, fy), (W - 14, fy)], fill=AMBER, width=2)
    d.text((14, fy + 5),
           "Checked story by story against 3 Dec 2026 reporting. Sources: Reuters · AP · BBC · "
           "AFP · Al Jazeera · UN/WMO · FAO · CNBC · Guardian · ESA · CAF",
           font=font(REG, 11), fill=MUT)
    d.text((14, fy + 19),
           "Atlas layout: stories grouped by region, numbered 1-44. Figures are as reported on the day.",
           font=font(ITAL, 11), fill=(130, 155, 182))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
