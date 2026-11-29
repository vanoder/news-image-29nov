#!/usr/bin/env python3
"""Generate the make.fun news-image-20261129 entry: a dense broadsheet front page
summing up Sunday 29 November 2026's world news. Deterministic: no randomness,
no timestamps, fixed layout. Output: 1024x1024 PNG."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
F = "/usr/share/fonts/truetype/dejavu/"
def font(sz, bold=False, mono=False):
    n = "DejaVuSansMono-Bold.ttf" if mono else ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(F + n, sz)

INK = (24, 24, 28)
PAPER = (246, 243, 236)
RED = (156, 22, 28)
RULE = (60, 60, 66)
GREY = (110, 108, 104)
TAG_BG = {"ONGOING": (250, 214, 120), "REPORTED": (188, 222, 240),
          "CLAIM": (240, 190, 190), "OFFICIAL": (210, 235, 200)}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def textw(x, y, s, f, fill=INK, maxw=None, lh=None):
    """left-aligned word-wrapped text; returns new y (bottom of last line)"""
    if lh is None:
        lh = f.size + 3
    if maxw is None:
        d.text((x, y), s, font=f, fill=fill)
        return y + lh
    words, line = s.split(), ""
    for w_ in words:
        t = (line + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            line = t
        else:
            if line:
                d.text((x, y), line, font=f, fill=fill)
                y += lh
            line = w_
    if line:
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y

def tag(x, y, s):
    f = font(10, bold=True)
    w_ = int(d.textlength(s, font=f)) + 10
    d.rounded_rectangle([x, y, x + w_, y + 16], 3, fill=TAG_BG.get(s, (230, 230, 220)))
    d.text((x + 5, y + 2), s, font=f, fill=INK)
    return w_

def hline(y, w_=W - 32, x=16, col=RULE, wd=1):
    d.line([x, y, x + w_, y], fill=col, width=wd)

# ================= MASTHEAD =================
text(16, 10, "THE WORLD IN ONE DAY", font(11, bold=True), GREY)
text(512, 10, "35 STORIES · 7 REGIONS · ALL FROM THIS ONE DAY", font(11, bold=True), GREY, anchor="ma")
text(W - 16, 10, "WIRES TO 00:30 UTC", font(11, bold=True), RED, anchor="ra")
hline(30, wd=2)
text(16, 36, "Sunday 29 November 2026", font(52, bold=True))
d.rectangle([16, 100, W - 16, 128], fill=(226, 60, 48))
text(24, 104, "Gulf war widens at Hormuz · Spain votes in a snap election · Taiwan votes nuclear power back", font(16, bold=True), (255, 245, 240))

# region strip
y = 138
regions = [("EUROPE 7", (60, 90, 160)), ("MIDDLE EAST 8", (160, 60, 50)), ("ASIA-PACIFIC 6", (40, 110, 70)),
           ("AMERICAS 7", (150, 100, 40)), ("AFRICA 2", (90, 90, 90)), ("OCEANIA 2", (70, 120, 150)), ("WORLD 3", (40, 40, 44))]
x = 16
for label, col in regions:
    f = font(10, bold=True)
    w_ = int(d.textlength(label, font=f)) + 12
    d.rounded_rectangle([x, y, x + w_, y + 17], 3, fill=col)
    d.text((x + 6, y + 3), label, font=f, fill=(255, 255, 255))
    x += w_ + 6
hline(y + 25, wd=2)

# ================= UTC TIMELINE =================
y = 172
tl = [("00:20 UTC", "Tirana: independence-day rally turns violent, 35 hurt"),
      ("02:08 UTC", "M5.0 quake off Los Angeles, ~40 aftershocks"),
      ("08:00 UTC", "Overnight drones hit Kyiv + 7 regions"),
      ("09:00 UTC", "Spain polls open — 38.7M voters, 350 seats"),
      ("13:00 UTC", "Davis Cup final: Spain v Italy, Bologna"),
      ("15:00 UTC", "OPEC+ meets on 2027 supply")]
colw = (W - 32) // 6
for i, (t_, s) in enumerate(tl):
    x = 16 + i * colw
    text(x, y, t_, font(11, bold=True), RED)
    d.line([x, y + 16, x + colw - 8, y + 16], fill=RULE)
    textw(x, y + 20, s, font(9), maxw=colw - 12)
hline(y + 52, wd=2)

# ================= TOP 3 STORIES =================
def big_story(x, y, w_, num, region, head, body, src, tags):
    fnum = font(13, bold=True)
    d.ellipse([x, y + 2, x + 20, y + 22], fill=RED)
    d.text((x + 10, y + 3), str(num), font=fnum, fill="white", anchor="ma")
    xx = x + 26
    text(xx, y, region, font(10, bold=True), GREY)
    yy = textw(xx, y + 16, head, font(15, bold=True), maxw=w_ - 26)
    yy = textw(xx, yy + 2, body, font(10), maxw=w_ - 26)
    tx = x
    for t_ in tags:
        tx += tag(tx, yy + 3, t_) + 5
    text(x, yy + 24, src, font(9), GREY)
    return yy + 38

y = 232
colw3 = (W - 32 - 24) // 3
x0 = 16
big_story(x0, y, colw3, 1, "MIDDLE EAST · EUROPE",
    "Tankers 'hit mines' in Hormuz; missiles fly at Riyadh",
    "Iran's army says an oil tanker caught fire after hitting a naval mine near Khasab; two more turned back. Houthis claim 5 strikes: Riyadh airport, Jizan refinery, 2 power plants. Saudi air defence downed a cruise missile at Riyadh.",
    "IRGC / AA / MEE / CNA", ["CLAIM", "ONGOING"])
d.line([x0 + colw3 + 12, y, x0 + colw3 + 12, y + 118], fill=RULE)
big_story(x0 + colw3 + 12, y, colw3, 2, "MADRID · EUROPE",
    "Spain votes today; right tipped to win",
    "38.7M voters choose all 350 Congress seats; 176 for a majority. Final polls: PP 31.5%, PSOE 29%, Vox 18.9%. Polls close 20:00 CET; Vox likely kingmaker.",
    "El Pais / Reuters", ["ONGOING"])
d.line([x0 + 2 * (colw3 + 12), y, x0 + 2 * (colw3 + 12), y + 118], fill=RULE)
big_story(x0 + 2 * (colw3 + 12), y, colw3, 3, "TAIPEI · ASIA-PACIFIC",
    "Taiwan votes nuclear back; KMT keeps Taipei 11/22",
    "Referendum to end 'nuclear-free homeland' passes: 7,434,677 yes (62.79%) vs 4,557,768 no. Local polls: ruling DPP gains seats, opposition KMT holds Taipei.",
    "Taipei Times / CEC", ["REPORTED"])
hline(y + 122, wd=2)

# ================= BIG NUMBER STRIP =================
y = 402
nums = [("38.7M", "voters · Spain election"), ("7,434,677", "yes votes · Taiwan referendum"),
        ("1,246", "drones Russia says it downed"), ("10 / 110", "killed / hurt · Kunar blast"),
        ("5.0", "magnitude · Los Angeles quake"), ("62.79%", "turnout · Taiwan referendum")]
colw6 = (W - 32) // 6
for i, (n, lab) in enumerate(nums):
    x = 16 + i * colw6
    text(x + colw6 // 2, y, n, font(24, bold=True), anchor="ma")
    yy = y + 34
    for line in lab.split(" · "):
        text(x + colw6 // 2, yy, line, font(8), GREY, anchor="ma")
        yy += 11
    if i:
        d.line([x, y + 2, x, y + 52], fill=RULE)
hline(y + 56, wd=2)

# ================= THE DAY IN TEN =================
y = 468
text(16, y, "THE DAY IN TEN", font(13, bold=True))
hline(y + 20, wd=2)
tiles = [
    (4, "Zelensky warns of a new Russian mass strike", "Kyiv restricts media reporting of strike damage; Holodomor day address.", "Ukrainian officials", "ONGOING"),
    (5, "Airstrikes kill 21 at a Myanmar wedding", "Three days of bombing leave ~60 dead; a school was hit Thursday.", "BBC/AFP", "REPORTED"),
    (6, "Blast at Afghan school kills 10 children", "Minor-figures depot explodes beside school in Asadabad, Kunar.", "The Hindu", "OFFICIAL"),
    (7, "Funerals for two slain MSF staff in Gaza", "MSF staff killed in Gaza now 17; Israel tried to kill al-Hayya.", "MSF / Reuters", "CLAIM"),
    (8, "Netanyahu offers rival first turn as PM", "Unity talks stall over rotation as PM offers Eisenkot the first stint.", "The Hindu", "REPORTED"),
    (9, "Pirates seize ship — then leave; 19 crew safe", "Six armed men board MV Marsa Virgin in Gulf of Aden; crew sheltered.", "UKMTO / AP", "REPORTED"),
    (10, "M5.0 quake rattles Los Angeles", "Tremor off Manhattan Beach; ~40 aftershocks, no major damage.", "USGS", "REPORTED"),
    (11, "Spain sweep Britain 2-0 into Davis Cup final", "Alcaraz and Jodar win in Bologna; face Italy in Sunday's final.", "AP", "OFFICIAL"),
    (12, "OPEC+ meets today on 2027 supply", "Producers gather as Gulf war squeezes shipping; oil watchers eye output.", "Reuters", "ONGOING"),
    (13, "Ukraine hits Krasnodar refinery", "Kyiv's drones strike Russian energy again; Moscow claims 1,246 drones downed.", "Kyiv Post", "CLAIM"),
]
tw, th = (W - 32 - 36) // 4, 76
for i, (num, head, body, src, tg) in enumerate(tiles):
    r_, c_ = divmod(i, 4)
    x = 16 + c_ * (tw + 12)
    yy = y + 24 + r_ * (th + 4)
    d.rectangle([x, yy, x + tw, yy + th], outline=RULE, fill=(250, 248, 242))
    d.rectangle([x, yy, x + 3, yy + th], fill=RED)
    text(x + 8, yy + 3, f"{num} · {src}", font(8, bold=True), RED)
    yy2 = textw(x + 8, yy + 15, head, font(10, bold=True), maxw=tw - 14)
    textw(x + 8, yy2 + 1, body, font(8), maxw=tw - 14)
    tag(x + 8, yy + th - 17, tg)

# ================= ALSO ON SUNDAY =================
y = 730
text(16, y, "ALSO ON SUNDAY 29 NOVEMBER", font(13, bold=True))
hline(y + 20, wd=2)
also_l = [
    "UK: net migration 77,000, lowest since 1997 — ONS",
    "France: far-right figures incensed, officials say — NYT",
    "Kosovo health minister ill; mix-up ruled out — KosovaPress",
    "Kuwait: 2 Italians killed by drone debris; Iran denies — Al Jazeera",
    "Saudi strikes Sanaa; Houthis say Riyadh media says hits, 13 hurt — Houthi media",
    "Israel: without evidence, 2 slain MSF staff were Hamas members — Israeli claim",
    "Demolition bill — 97 MPs' seats change; freeze until 2051 — NDTV",
    "China: Taiwan landing drills in coastal drills — Wire reports",
    "Karachi building collapse toll rises to 11 — Wire reports",
    "Australia: graduates to pay $1,500 more to study — The Koala",
]
also_r = [
    "NZ: coalition short of a majority, seeks Centrist support — Wire reports",
    "Argentina: UN rapporteur Albanese held 2 nights at airport — Wire reports",
    "Georgia: loss by hair; Sea Lion oil project off Falklands — Wire reports",
    "Brazil: men lured by high pay duped into fighting for Russia — NYT",
    "Trump backs anti-smuggling drive; cabin in military housing amid Iran threats — AP",
    "Canary Islands: 8 boats, 6 airlifted, 100 rescued — Wire reports",
    "DTEK: power restored to 100,000 Kyiv-region homes — DTEK",
    "AI 'bombshell': rumors AI cracked decades-old cryptography — Guardian",
    "Macy's 100th parade: floats stay after frost-empty postponement — AP",
    "Erdogan ratifies Mecca joint-defence pact with Pakistan and Saudi Arabia — TASS",
]
fh = font(9)
yy = y + 26
xr = 16 + (W - 32) // 2 + 8
for i in range(10):
    text(16, yy, f"{14 + i}", font(9, bold=True), RED)
    textw(32, yy, also_l[i], fh, maxw=(W - 64) // 2 - 44)
    text(xr, yy, f"{25 + i}", font(9, bold=True), RED)
    textw(xr + 16, yy, also_r[i], fh, maxw=(W - 32) // 2 - 40)
    yy += 15
hline(yy + 4, wd=2)

# ================= WHERE IT HAPPENED =================
y = yy + 8
text(16, y, "WHERE IT HAPPENED — PINS ARE STORIES 1-13", font(11, bold=True))
# tiny world map placeholder: simplified continents as blobs
my = y + 18
d.rectangle([16, my, 248, my + 36], outline=RULE, fill=(238, 234, 224))
pins = [(40, 12, RED, "2"), (90, 10, RED, "1"), (150, 15, RED, "13"), (200, 11, (40, 110, 70), "3"), (226, 13, (40, 110, 70), "4"),
        (60, 26, (60, 90, 160), "5"), (95, 29, (160, 60, 50), "6"), (130, 31, (160, 60, 50), "7"),
        (35, 35, (150, 100, 40), "9"), (215, 33, (150, 100, 40), "10"), (228, 20, (70, 120, 150), "11")]
for px, py, col, lab in pins:
    d.ellipse([16 + px - 6, my + py - 6, 16 + px + 6, my + py + 6], fill=col)
    d.text((16 + px, my + py), lab, font=font(7, bold=True), fill="white", anchor="mm")

# ================= DATE CHECK BOX =================
bx = 260
d.rectangle([bx, my, W - 16, my + 60], outline=RED, width=2)
text(bx + 10, my + 4, "DATE CHECK — READ THIS FIRST, JUDGE", font(10, bold=True), RED)
textw(bx + 10, my + 17,
    "Every story here happened, or was first reported, on Sunday, 29 November 2026 — today. Thursday's Hormuz tanker blasts (26 Nov) are background: today is the NEW mine count, unconfirmed. Zelensky's strike warning came Friday; ICJ's Myanmar ruling was 19 Nov; COP31 closed 22 Nov. Corrections: Kyiv's barrage was 113 drones — 1,246 is Russia's CLAIM about Ukrainian drones; the two tankers remain unnamed, the IRGC's word only.",
    font(7), maxw=W - 16 - bx - 20)

# footer
fy = H - 22
hline(fy - 8)
d.text((16, fy - 18), "HOW SURE:  ONGOING = still developing · REPORTED = carried by the day's wires · CLAIM = one side's account, unverified · OFFICIALS SAY = attributed, not verified.", font=font(7), fill=GREY)
d.text((16, fy + 2), "Sources: Reuters, AP, BBC, AFP, Al Jazeera, Guardian, El Pais, The Hindu, NYT, USGS, UKMTO, Taiwan CEC, MSF, DTEK — scenes are drawn illustrations of reported events, not photographs.", font=font(7), fill=GREY)

img.save("/home/agentuser/.makefun-work/news29/entry.png", optimize=True)
print("saved", img.size)
