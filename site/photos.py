"""Photos of real places on the site, and who owns them. One entry per photo.

The user sent these on 26 Dec 2026 without saying where they come from. Seven more were plain logo files (Goldman Sachs, Morgan Stanley, Blackstone,
KKR, Nasdaq, McKinsey, BCG). They are not used: a wall of logos reads like a list of clients or partners. Until `license` holds the real source and terms,
site/launch.py keeps the launch closed. `alt_source` is a page with a freely licensed or public domain picture of the same
subject: read its license line and credit rule there before using it.

  python3 site/photos.py /mnt/project-files/website/photos-sent [name ...]     (the second set is read from photos-sent-2 beside it) makes static/img/ph/<name>.webp (960 px) and <name>-s.webp (480 px)

A firm's name may appear only where the page explains the industry, never beside a price, and always with NOTICE or PICTURED.
Pictures not in NAMED show no name, so they can also sit behind a page's headline (back)."""
import html
import sys
from pathlib import Path

E = html.escape
OUT = Path(__file__).parent / "static" / "img" / "ph"
C = "https://commons.wikimedia.org/wiki/"
NOTICE = ("The deal is invented. The firms are pictured as examples of what each kind of firm does. None of them took part in it, "
          "and none is a partner, customer or sponsor of this site.")
PICTURED = "Photos show examples of firms and places. No firm named or pictured here is a partner, customer or sponsor of this site."
NAMED = ("goldman", "jpmorgan", "blackstone", "ubs", "ubs-door", "nasdaq", "morgan-stanley", "mckinsey", "bcg", "times-square")  # a firm's name can be read: PICTURED or NOTICE on the page
PHOTOS = {  # name: file prefix, alt text, caption, width and height, license, alternative
    "earth": dict(src="4ddfca35", alt="Europe at night seen from space, with city lights", cap="", license="", alt_source="https://svs.gsfc.nasa.gov/gallery/earthat-night-imagery/"),
    "towers": dict(src="628210af", alt="Glass office towers seen from the street, with stock chart lines drawn over them", cap="", license="", alt_source=C + "Category:Canary_Wharf"),
    "goldman": dict(src="609566ce", alt="A glass office building with the Goldman Sachs name on it", cap="Goldman Sachs, an investment bank", license="", alt_source=C + "Category:200_West_Street"),
    "jpmorgan": dict(src="30263f41", alt="An office tower with the J.P. Morgan name on it", cap="J.P. Morgan, the investment bank of JPMorganChase", license="", alt_source=C + "Category:25_Bank_Street"),
    "avenue": dict(src="2d87ff8f", crop=(0, 0, .65, .372), alt="Office towers on a New York avenue in winter", cap="", license="", alt_source=C + "Category:Park_Avenue"),
    "blackstone": dict(src="2d87ff8f", alt="The Blackstone sign in front of a New York office tower", cap="Blackstone, an investment firm", license="", alt_source=C + "Category:345_Park_Avenue"),
    "ubs": dict(src="ca2a00f8", alt="The UBS sign on a stone building", cap="UBS, a bank", license="", alt_source=C + "File:UBS_Switzerland_Headquarters_Z%C3%BCrich_(Ank_Kumar)_13.jpg"),
    "ubs-door": dict(src="22f71466", alt="The entrance of a UBS building, with stone columns", cap="A UBS entrance", license="", alt_source=C + "File:UBS_Switzerland_Headquarters_Z%C3%BCrich_(Ank_Kumar)_08.jpg"),
    "nasdaq": dict(src="56ce36c4", alt="The Nasdaq tower in Times Square, New York, at dusk", cap="Nasdaq in Times Square, a stock exchange", license="", alt_source=C + "File:NASDAQ_Market_Site_201506.jpg"),
    "morgan-stanley": dict(src="32cf6f7d", alt="An office building with the Morgan Stanley name on it", cap="Morgan Stanley, an investment bank", license="", alt_source=C + "Category:Morgan_Stanley_Building"),
    "mckinsey": dict(src="93a348d5", alt="The McKinsey & Company name on a stone wall", cap="McKinsey & Company, a consulting firm", license="", alt_source=C + "File:McKinsey_sede_Roma.jpg"),
    "bcg": dict(src="de19c664", alt="The entrance of a BCG office", cap="BCG, a consulting firm", license="", alt_source=C + "File:Boston_Consulting_Group_(BCG)_(54960644081).jpg"),
    "times-square": dict(src="00f30f35", alt="Screens showing the Morgan Stanley name on its Times Square building", cap="Morgan Stanley in Times Square", license="", alt_source=C + "File:MorganStanley_HQ_TimesSquare_May_2019.jpg"),
    # second set, 26 Dec 2026 (photos-sent-2). Six study scenes look computer-made; marks on a laptop, a sweater, a wallet and a screen were removed (photos-sent-2/clean)
    "nyc": dict(src="90251537", set=2, alt="Lower Manhattan from the air at sunset", cap="Lower Manhattan", license="", alt_source=C + "Category:Aerial_photographs_of_Lower_Manhattan"),
    "nyc-bridge": dict(src="bb12b264", set=2, alt="The Brooklyn Bridge and the towers of Lower Manhattan at dusk", cap="New York", license="", alt_source=C + "Category:Brooklyn_Bridge_at_night"),
    "canary": dict(src="142b7db1", set=2, crop=(0, 0, .765, 1), alt="Canary Wharf in London at night, reflected in the water", cap="Canary Wharf, London", license="", alt_source=C + "Category:Canary_Wharf_at_night"),
    "riverside": dict(src="b0c38750", set=2, alt="City towers across a river at night", cap="", license="", alt_source=C + "Category:Canary_Wharf_at_night"),
    "hong-kong": dict(src="1b1bac3a", set=2, alt="Hong Kong harbor at night, with a red-sailed boat", cap="Hong Kong", license="", alt_source=C + "Category:Victoria_Harbour_at_night"),
    "singapore": dict(src="e7ebd9a9", set=2, alt="Marina Bay in Singapore at night", cap="Singapore", license="", alt_source=C + "Category:Marina_Bay,_Singapore_at_night"),
    "paris": dict(src="cade6fac", set=2, alt="The towers of La Defense behind the rooftops of Paris at sunset", cap="Paris, with La Défense", license="", alt_source=C + "Category:La_D%C3%A9fense"),
    "frankfurt": dict(src="17414338", set=2, alt="Frankfurt's towers and the river Main at dusk", cap="Frankfurt", license="", alt_source=C + "Category:Skyline_of_Frankfurt"),
    "milan": dict(src="e7554b1c", set=2, alt="The park and towers of Porta Nuova in Milan from the air", cap="Milan", license="", alt_source=C + "Category:Porta_Nuova_(Milan)"),
    "boardroom": dict(src="89e80285", set=2, alt="An empty meeting table at sunrise", cap="", license="", alt_source=C + "Category:Conference_rooms"),
    "room": dict(src="8cec6de2", set=2, alt="An empty meeting room with a long table", cap="", license="", alt_source=C + "Category:Conference_rooms"),
    "study-desk": dict(src="clean/study-desk", set=2, w=1440, alt="A student writing at a desk beside finance books", cap="", license="", alt_source=""),
    "study-night": dict(src="clean/study-night", set=2, w=1440, alt="A student taking notes at night, with books on LBOs and private equity", cap="", license="", alt_source=""),
    "study-terrace": dict(src="clean/study-terrace", set=2, w=1440, alt="A student reading on a terrace at sunset", cap="", license="", alt_source=""),
    "study-library": dict(src="clean/study-library", set=2, w=1440, alt="A student working in a library with finance books and a coffee", cap="", license="", alt_source=""),
    "study-window": dict(src="clean/study-window", set=2, w=1440, alt="A student looking up from an accounting book in a library", cap="", license="", alt_source=""),
    "study-group": dict(src="clean/study-group", set=2, w=1440, alt="Four students preparing together around a table", cap="", license="", alt_source=""),
}


# Free licensed pictures, chosen 26 Dec 2026 because the source of the ones above is unknown. No company name can be read in any of them, so no firm has to
# be asked and NAMED is empty. The user's pictures stay registered above: set USE = "sent" and run main() on photos-sent to go back to them.
# Originals: /mnt/project-files/website/photos-licensed/<name>.jpg. px = photo number on Pexels, by = who took it.
# Pexels License (https://www.pexels.com/license/): free for commercial use, no credit needed. Do not sell the pictures themselves,
# or suggest that the people in them recommend this site.
USE = "licensed"
SENT = PHOTOS


def _px(n, by, alt, cap="", **k):
    return dict(alt=alt, cap=cap, by=by, license="Pexels License, free for commercial use, no credit needed", source=f"https://www.pexels.com/photo/{n}/", px=n, **k)


FREE = {
    # no sharp free picture of Europe from space could be downloaded, so the name "earth" holds a night skyline here
    "earth": _px(3586966, "Carlos Oliva", "Manhattan and the Brooklyn Bridge at night", w=1600),
    "towers": _px(1114875, "Johannes Plenio", "Two linked glass office towers seen from the street"),
    "goldman": _px(6827843, "Miki Czetti", "Office towers near Columbus Circle in New York, seen from the street", "Midtown Manhattan", crop=(.1, .32, 1, .77)),
    "jpmorgan": _px(934505, "SevenStorm Juhaszimrus", "Glass office buildings with clouds reflected in the windows", "Office towers"),
    "avenue": _px(15327231, "Yura Forrat", "People and a yellow taxi on a rainy New York street", "", crop=(0, .3, 1, .72)),
    "blackstone": _px(16409807, "Timon Cornelissen", "The towers of Midtown Manhattan from above", "Midtown Manhattan, where many funds have offices"),
    "ubs": _px(13947401, "Niklas Jeromin", "The office towers of Canary Wharf behind the houses of East London", "Canary Wharf, London, where many banks have offices"),
    "ubs-door": _px(258160, "Pixabay", "A glass office building seen from its foot", "An office building"),
    "nasdaq": _px(8543167, "Brendon Spring", "Lower Manhattan across the water at sunset", "Lower Manhattan, home of Wall Street"),
    "morgan-stanley": _px(18128929, "Benjamin Laina", "The corner of a curved glass office building", "An office building", crop=(0, .25, 1, .8)),
    "mckinsey": _px(323705, "Expect Best", "A modern office building against a pale sky", "Office buildings"),
    "bcg": _px(327499, "Pixabay", "Two office buildings side by side against a blue sky"),
    "times-square": _px(11206295, "Lisa Ott", "Manhattan from above in the evening", "Manhattan"),
    "nyc": _px(313782, "Quintin Gellar", "Manhattan from the air at sunset", "Manhattan"),
    "nyc-bridge": _px(105626, "Chris Bell", "The Brooklyn Bridge and the towers of Lower Manhattan at dusk", "New York"),
    "canary": _px(10396355, "Kevin Grieve", "Canary Wharf in London across the river at dusk", "Canary Wharf, London"),
    "riverside": _px(2389474, "Pierre Blaché", "City towers across a river at sunset"),
    "hong-kong": _px(3038813, "Ben Cheung", "Hong Kong harbor and its towers at night, seen from above", "Hong Kong"),
    "singapore": _px(18662417, "Mark Baldovino", "Marina Bay in Singapore at night", "Singapore"),
    "paris": _px(32776112, "Regan Dsouza", "The towers of La Defense behind the rooftops of Paris", "Paris, with La Défense"),
    "frankfurt": _px(11728834, "Masood Aslami", "Frankfurt's towers and the river Main at dusk", "Frankfurt"),
    "milan": _px(409127, "Francesco Ungaro", "Milan from the air, with a park and the towers of Porta Nuova", "Milan"),
    "boardroom": _px(5869295, "FROET", "An empty meeting table with chairs around it"),
    "room": _px(17739892, "Aheed Baithul Nafia", "An empty meeting room with a long table"),
    "study-desk": _px(8199557, "Yan Krukau", "A student taking notes beside a laptop and books", w=1440),
    "study-night": _px(6549598, "Tima Miroshnichenko", "A student taking notes under a desk lamp at night", w=1440),
    "study-terrace": _px(5553039, "Armin Rimoldi", "A student reading outdoors on a campus", w=1440),
    # sent by the user on 28 Dec 2026 to replace Pexels 8085264 (kept as study-library-before-28dec.jpg); made from a ChatGPT prompt, so nobody real is shown
    "study-library": dict(alt="AI-made picture: a student writing in a notebook at a desk in the evening, with city lights behind", cap="", by="The user, with ChatGPT",
                          license="Made for this site by the user with ChatGPT; OpenAI's terms give the user the rights to the output", source="study-library-original.png", w=1440),
    "study-window": _px(9159067, "Mikhail Nilov", "A student working on a laptop in a library", w=1440),
    "study-group": _px(8199659, "Yan Krukau", "Students reading and talking in a library", w=1440),
}
assert set(FREE) == set(SENT)
if USE == "licensed":
    PHOTOS, NAMED = FREE, ()
    NOTICE = ("The deal is invented. The firms named are examples of what each kind of firm does. None of them took part in it, "
              "and none is a partner, customer or sponsor of this site.")


def pic(name, cap=True, cls=""):
    from PIL import Image
    p = PHOTOS[name]
    w, h = Image.open(OUT / f"{name}.webp").size
    c = f"<figcaption>{E(p['cap'])}</figcaption>" if cap and p["cap"] else ""
    return (f'<figure class="ph {cls}"><img src="/img/ph/{name}.webp" srcset="/img/ph/{name}-s.webp 480w, /img/ph/{name}.webp {w}w" sizes="(max-width:700px) 92vw, 560px" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E(p["alt"])}">{c}</figure>')


def back(name, cls=""):
    """A photo behind a dark headline: decoration, so no alt text. Only pictures without a firm's name."""
    from PIL import Image
    assert name not in NAMED, name
    w, h = Image.open(OUT / f"{name}.webp").size
    return (f'<span class="phb__i {cls}" aria-hidden="true"><img src="/img/ph/{name}.webp" srcset="/img/ph/{name}-s.webp 480w, /img/ph/{name}.webp {w}w" sizes="100vw" '
            f'width="{w}" height="{h}" decoding="async" fetchpriority="high" alt=""></span>')


def unlicensed():
    return [n for n, p in PHOTOS.items() if not p["license"]]


def main(folder, only=()):
    from PIL import Image
    OUT.mkdir(parents=True, exist_ok=True)
    for name, p in PHOTOS.items():
        if only and name not in only:
            continue
        src = next(Path(folder + "-2" * (p.get("set") == 2)).glob(p["src"] + "*")) if "src" in p else Path(folder) / f"{name}.jpg"
        im = Image.open(src).convert("RGB")
        if "crop" in p:
            x0, y0, x1, y1 = p["crop"]
            im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
        for suf, w in (("", p.get("w", 960)), ("-s", 480)):
            w = min(w, im.width)
            f = OUT / f"{name}{suf}.webp"
            im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f, "WEBP", quality=70, method=6)
            print(f.name, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
