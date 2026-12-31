"""Company deck 1 (Tue 5 Jan 2027): how McKinsey says it tests consulting applicants. Read 31 Dec 2026 on its own careers pages (SOURCES);
nothing here comes from forums or prep companies."""
import products

SLUG, SERIES, KIND, PRODUCT = "c3d-mckinsey-three-tests", "Inside the firm", "company", "behavioral"
SOURCES = ["https://www.mckinsey.com/careers/interviewing", "https://www.mckinsey.com/careers/mckinsey-digital-assessment"]


def s1(k):
    k.door((0, 1.2, 0), 2.3, 3.7, 58, col="blue")
    for i, (t, c, x, y) in enumerate((("A game", "gold", -2.1, -1.1), ("A story", "mint", .05, -1.3), ("A case", "coral", 2.2, -1.1))):
        k.block(1.95, 1.05, (x, y, 0), c, str(i + 1), t, d=.9, size=.44)


def s2(k):
    k.laptop((0, .4, .0), [("", None, 3.6)], 4.7, 6)
    import math
    a = math.radians(6)
    for i, (x, z, c) in enumerate(((-1.5, .7, "mint"), (-.75, .7, "blue"), (-.75, 1.45, "gold"), (0, .7, "coral"), (0, 1.45, "mint"), (0, 2.2, "blue"), (1.45, 1.9, "gold"))):
        k.box(.68, .5, .68, (x * math.cos(a), .25 + x * math.sin(a), z), c, 6, bevel=.07)
    k.arrow((1.4, -.1, 1.8), (.85, -.15, 1.15), .05, "white")


def s3(k):
    k.card(2.75, 3.5, [("1", "mint", 2.2), ("A time you", None, .72), ("led people", None, .72)], (-1.6, 0, 0), "slate", 10, .3, .56)
    k.card(2.75, 3.5, [("2", "gold", 2.2), ("A time you", None, .72), ("got stuck", None, .72)], (1.6, 0, 0), "slate", -4, .3, .56)


def s4(k):
    k.block(3.9, 2.35, (0, .2, 0), "mint", "First", "Why you did it", size=.52)
    k.block(2.7, 1.0, (0, .2, 2.4), "slate", None, "What you did", size=.36, d=1.2)


def s5(k):
    k.block(2.9, .95, (0, 0, 3.2), "coral", None, "Profit is down", size=.36, d=.9)
    for x, t, c in ((-1.7, "Revenue?", "blue"), (1.7, "Costs?", "gold")):
        k.block(2.4, .9, (x, 0, 1.65), c, None, t, size=.38, d=.9)
        k.rod((x * .35, .2, 3.25), (x, .2, 2.5), .05, "white")
        for dx, u in ((-.75, "Price" if x < 0 else "Fixed"), (.75, "Volume" if x < 0 else "Variable")):
            k.block(1.36, .72, (x + dx, 0, 0), "slate", None, u, size=.28, d=.9)
            k.rod((x + dx * .4, .2, 1.7), (x + dx, .2, .7), .04, "white")


def s6(k):
    for i in range(3):
        k.box(1.5, 1.5, 1.25, (-1.95, .5, i * 1.2), "slate", rot=8, bevel=.1)
    k.text("Template", k.face((-1.95, .5, 0), 1.5, 8, 0, 1.82), .36, "white", 8, width=1.3)
    for i, (w, h, c, x) in enumerate(((2.9, 1.2, "blue", 0), (2.2, 1.0, "mint", -.2), (1.4, .9, "gold", .15))):
        k.box(w, 1.5, h, (1.35 + x, 0, (0, 1.24, 2.28)[i]), c, rot=-4 + i * 7, bevel=.1)
    k.text("Your plan", (1.35, -.85, .6), .5, "ink", -4)


def s7(k):
    for i, (b, c) in enumerate((("Solve: go in rested", "mint"), ("Two examples, with the why", "blue"), ("Their sample cases, out loud", "gold"))):
        z = 3.02 - i * 1.5
        k.box(6.4, .8, 1.36, (0, .2, z), "slate", bevel=.12)
        k.block(1.15, 1.36, (-2.65, .1, z), c, None, str(i + 1), d=1.1, size=.8)
        k.text(b, (.55, -.24, z + .68), .42, "white", width=4.8)


SLIDES = [
    dict(head="Want to get into McKinsey?", accent="3 tests to know.", size=80, scene=s1, cam=dict(across=7.9, drop=.105)),
    dict(head="Test 1:", accent="a game called Solve.", col="mint", size=80, sub="For most consulting roles. McKinsey says there's no need to prepare for it.", scene=s2, cam=dict(drop=.1)),
    dict(head="Test 2: your stories.", accent="Bring two.", col="blue", size=80, sub="McKinsey suggests two personal examples. The two topics here are ours, to practice.", scene=s3),
    dict(head="Lead with why,", accent="then what.", col="mint", size=80, sub="Its advice for that interview: reasoning first, not actions.", scene=s4),
    dict(head="Test 3:", accent="a business case.", col="coral", size=80, sub="They want to see how you break down a problem. This one is our example.", scene=s5),
    dict(head="Leave the template", accent="at home.", size=80, sub="McKinsey says there isn't one logical solution, and asks for tailored ones.", scene=s6),
    dict(head="Your prep list", accent="for this week.", col="mint", size=80, scene=s7, save=True, note="McKinsey's careers page has free sample cases."),
    products.slide(PRODUCT, "Practice your stories", "out loud."),
]
CAPTION = """Want to get into McKinsey? Its careers page describes 3 tests for consulting roles.

1. Solve, a problem-solving game most consulting applicants play. McKinsey says there's no need to prepare.
2. The personal experience interview. Bring 2 examples, and lead with why you did it before what you did.
3. The problem-solving interview, also called a case. There isn't one logical solution, so a memorised framework won't carry you.

Do one case this week. Out loud. Its site has free ones, and Beautify, Diconsa and Electro-Light all come with suggested answers you can check yourself against.

Steps differ by role and office, and your recruiter confirms the ones you'll actually get before the day. Read on McKinsey's own careers pages on 31 December 2026.

Our behavioral question bank has 180 fit questions with sample answers. It's written for banking, but your stories work in both. $19, link in bio.

Send this to a friend who's applying to consulting.

Not affiliated with McKinsey & Company.

#consulting #mckinsey #caseinterview #internship"""
