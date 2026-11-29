#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Saturday 28 November 2026.

A single 1024x1024 newspaper front page summarising the day's world news.
Pure Pillow, deterministic: fixed fonts, fixed layout, no randomness, no
network. Run: python3 draw.py  -> writes entry.png next to this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 232)
INK = (17, 17, 17)
GREY = (90, 86, 78)
RED = (158, 28, 28)
RULE = (40, 40, 40)
SECTION_BG = (26, 26, 26)
SECTION_FG = (247, 243, 232)
LEAD_BG = (255, 252, 244)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "AFGHANISTAN  •  LEAD STORY",
    "headline": "Blast beside Afghan school kills seven pupils, injures nearly 100",
    "dek": ("An explosion at a mining-explosives depot next to a middle "
            "school in Asadabad, Kunar, on Saturday morning. Officials blame "
            "negligence at the depot and warn the toll may rise."),
}

# (section, [ (headline, one-line dek), ... ]) per column.
# Headlines ~40 chars, deks ~50 chars: each item fits in ~2 lines total.
COLUMNS = [
    [("EUROPE", [
        ("Germany passes record \u20ac556bn budget",
         "Bundestag 317-260; \u20ac210bn borrowing, \u20ac12bn for Ukraine."),
        ("Spain votes Sunday in snap election",
         "Polls put the People's Party ahead of PM Sanchez."),
        ("UK energy bills to rise 26% in January",
         "Households face a steep winter jump in costs."),
        ("Russia bans buckwheat exports for 6 months",
         "Moscow steadies the domestic market."),
        ("Erdogan to meet Greek leader in Istanbul",
         "Turkey-Greece talks amid regional tensions."),
    ]),
     ("AFRICA", [
        ("Cult leader guilty over 123 deaths",
         "Mackenzie told followers to fast to death."),
        ("Uganda begins first mRNA Ebola trial",
         "Vaccine targets the Bundibugyo strain."),
        ("Eight bodies found on migrant boat",
         "Dead found on Atlantic crossing to Canaries."),
        ("UN: hunger to deepen in 16 countries",
         "Sudan and Yemen face the gravest risk."),
     ]),
     ("MARKETS & TECH", [
        ("Stocks rebound as AI fears ease",
         "S&P 500 +1.6% to 7,297; Shanghai +3.73%."),
        ("OpenAI countersues Apple",
         "Accuses Apple of supplier pressure, file theft."),
     ]),
     ("SPORT", [
        ("Forest edge Chelsea 3-2",
         "Five-goal thriller at the City Ground."),
     ])],
    [("MIDDLE EAST", [
        ("Houthi missile at Riyadh intercepted",
         "Third weapon type fired at kingdom in 72 hours."),
        ("Israeli strike kills two MSF staff",
         "Army admits Gaza clinic strike; MSF toll now 17."),
        ("US disables ship in Iran blockade row",
         "Pacific Archer stopped in the Gulf of Oman."),
        ("Iranian drone killed two Italians in Kuwait",
         "Rome blames a Tehran-built drone."),
        ("Lebanon faces vacuum as UNIFIL exits",
         "Peacekeepers leave the south after 50 years."),
    ]),
     ("ASIA-PACIFIC", [
        ("Taiwan votes as China sends warplanes",
         "Local polls in 22 cities; nuclear referendum."),
        ("Labor loses Victoria after 12 years",
         "Jess Wilson to be first elected female premier."),
        ("Myanmar wedding strike kills about 20",
         "Venue hit as fighting rages, witnesses say."),
        ("N. Korea hackers launder $6.3bn crypto",
         "Stolen funds washed through global networks."),
        ("Denisovan remains found in China",
         "Fossils reveal an unknown archaic lineage."),
        ("Saudi hit '7 Dogs' opens in China",
         "Kingdom's biggest action film hits cinemas."),
     ])],
    [("AMERICAS", [
        ("Magnitude 5.0 quake jolts Los Angeles",
         "Tremor off Manhattan Beach; no major damage."),
        ("Peru helicopter crash kills eight",
         "Air force chopper down on rescue mission."),
        ("El Ni\u00f1o floods hit Peru and Ecuador",
         "2,000 families hit in Piura; 34 dead in Ecuador."),
        ("Mexico complains over DEA tip lines",
         "Mexico City protests US hotlines on its soil."),
        ("Falklands drilling bid rejected",
         "Judges let oil exploration proceed."),
        ("Lula picks Trabuco as finance chief",
         "Banker to steer Brazil's economy."),
    ]),
     ("MARKETS & TECH", [
        ("Gold climbs to $3,668.50 an ounce",
         "Safe-haven demand lifts bullion."),
        ("Anthropic jumps 11% past IPO price",
         "Shares recover to $91.88 after early slide."),
     ]),
     ("SPORT & CULTURE", [
        ("Brentford stun Man Utd 3-0",
         "Pochettino's first home game ends in defeat."),
        ("USWNT book World Cup with 8-0 win",
         "United States thrash El Salvador."),
        ("Italy reach Davis Cup final",
         "Musetti stars; Spain await in Bologna."),
        ("MI Emirates win Super Over thriller",
         "Pooran's last-ball six seals 186-run tie."),
     ])],
]

FOOTER_LEFT = "S&P 500 7,297 (+1.6%)  •  Brent $90.84  •  Gold $3,668.50  •  EUR/USD 1.09"
FOOTER_RIGHT = "Price: one day's news  •  No. 332"


# ---------------------------------------------------------------- drawing
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_mast = font(SERIF, 68)
    f_date = font(SANS_B, 16)
    f_tag = font(SANS, 13)
    f_kicker = font(SANS_B, 13)
    f_lead_head = font(SERIF, 38)
    f_lead_dek = font(SANS, 16)
    f_sec = font(SANS_B, 14)
    f_head = font(SANS_B, 13)
    f_dek = font(SANS, 11)

    MX = 34  # side margin
    # ---- masthead ----
    y = 22
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, y), title, font=f_mast, fill=INK)
    y += 86
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=3)
    y += 7
    date_line = "SATURDAY 28 NOVEMBER 2026"
    dw = d.textlength(date_line, font=f_date)
    d.text(((W - dw) / 2, y), date_line, font=f_date, fill=RED)
    y += 24
    tag = "One day. One page. The world, summed up."
    tw2 = d.textlength(tag, font=f_tag)
    d.text(((W - tw2) / 2, y), tag, font=f_tag, fill=GREY)
    y += 22
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=1)

    # ---- lead story (box height measured from its wrapped content) ----
    y += 10
    lead_top = y
    head_lines = wrap(d, LEAD["headline"], f_lead_head, W - 2 * MX - 32)
    dek_lines = wrap(d, LEAD["dek"], f_lead_dek, W - 2 * MX - 32)
    lead_h = 12 + 18 + len(head_lines) * 44 + 4 + len(dek_lines) * 21 + 12
    d.rectangle([MX, y, W - MX, y + lead_h], fill=LEAD_BG, outline=RULE, width=1)
    d.text((MX + 16, y + 12), LEAD["kicker"], font=f_kicker, fill=RED)
    y += 12 + 18
    y = draw_lines(d, head_lines, MX + 16, y, f_lead_head, INK, 44)
    y += 4
    y = draw_lines(d, dek_lines, MX + 16, y, f_lead_dek, (50, 48, 42), 21)
    y = lead_top + lead_h + 10
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=2)

    # ---- three columns ----
    col_gap = 18
    col_w = (W - 2 * MX - 2 * col_gap) // 3
    col_x = [MX, MX + col_w + col_gap, MX + 2 * (col_w + col_gap)]
    body_top = y + 12
    body_bottom = H - 52
    for ci, sections in enumerate(COLUMNS):
        x = col_x[ci]
        cy = body_top
        for sec_name, items in sections:
            # section header bar
            d.rectangle([x, cy, x + col_w, cy + 24], fill=SECTION_BG)
            d.text((x + 8, cy + 5), sec_name, font=f_sec, fill=SECTION_FG)
            cy += 24 + 6
            for headline, dek in items:
                h_lines = wrap(d, headline, f_head, col_w)
                cy = draw_lines(d, h_lines, x, cy, f_head, INK, 16)
                cy += 1
                dek_lines = wrap(d, dek, f_dek, col_w)
                cy = draw_lines(d, dek_lines, x, cy, f_dek, (74, 70, 62), 14)
                cy += 7
                d.line([(x, cy - 3), (x + col_w, cy - 3)], fill=(200, 194, 178), width=1)
            cy += 3
        # vertical rule between columns
        if ci < 2:
            d.line([(x + col_w + col_gap // 2, body_top),
                    (x + col_w + col_gap // 2, body_bottom)],
                   fill=(200, 194, 178), width=1)

    # ---- footer ----
    fy = H - 40
    d.line([(MX, fy), (W - MX, fy)], fill=RULE, width=2)
    d.text((MX, fy + 10), FOOTER_LEFT, font=f_tag, fill=GREY)
    rw = d.textlength(FOOTER_RIGHT, font=f_tag)
    d.text((W - MX - rw, fy + 10), FOOTER_RIGHT, font=f_tag, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()

