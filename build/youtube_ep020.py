"""
YouTube #20 (3 Dec 2026), a documentary day (what-if films alternate with documentaries from 30 Nov; #19 on 2 Dec was
the what-if): the Dutch East India Company (VOC), 1602 to 1612. In 1602, 1,143 people in Amsterdam bought into one
new company, on a charter that promised to wind it up after ten years and return the capital. In July 1612 the States
General let it ignore that liquidation; the capital stayed for good, and the only way out was to sell to someone else.
The central question: why can't you hand a share back to the company? Made to docs/production/long-form-standard.md
"FIRST" (no subtitles in the picture, at most 5 minutes, EMMA, spark-yellow thumbnails, library music). Visual plan:
build/plans/ep020.md. Calculations: build/plans/ep020_checks.py.

Point of view (ours, labelled): the stock market was not designed; it grew out of a dropped promise and investors who
still needed a way out. The researchers' own argument (Gelderblom and Jonker 2004) is that transferable VOC shares
created a busy secondary market before public debt did; we keep their words and ours apart.

Every figure, sourced (only pages opened in this run, 3 Dec 2026):
  [GDJ12] Gelderblom, de Jong and Jonker, "The Formative Years of the Modern Corporation: The Dutch East India Company
          VOC, 1602-1623", ERIM report ERS-2012-007-F&A (published in the Journal of Economic History 73(4), 2013):
          "In seven years they sent separate expeditions totaling 80 ships" (p.6); the Estates General "strove to merge
          the various local initiatives into a single, strong company" (p.6); "the company's 6.4 million guilders'
          capital" paid up in four installments (p.7); "After ten years the entire concern was to be liquidated and the
          capital returned to shareholders" (p.7); in July 1612 "the Estates General formally allowed the company to
          ignore the statutory liquidation due that year" (p.17); the company obtained a permanent capital in 1612
          (p.4); dividends "an initial 125 per cent in mace or money" (75% on 30 Aug 1610, 50% on 15 Sep 1610, fn 13),
          1610-1612 dividends 162.5%, 10.4 million guilders (p.14); shareholders largely refused dividends in kind
          (pp.14-15).
  [GDJ10] Gelderblom, de Jong and Jonker, "An Admiralty for Asia: Isaac le Maire and conflicting conceptions about the
          corporate governance of the VOC", ERIM ERS-2010-026-F&A: the share price fell "from 140 per cent in 1605 down
          to 80 in 1606" (p.30), put down to discontent over dividends and bad news from Asia; Le Maire left the board in
          1605 (p.29) and made his "famous bear raid on VOC shares" in 1609 (p.3); a ban on naked shorting promulgated
          on 27 February (1610) (p.49, fn 39); "share trading gave investors a very convenient exit option" (p.27).
  [GJ04]  Gelderblom and Jonker, "Completing a Financial Revolution ... 1595-1612", Journal of Economic History 64(3),
          2004 (abstract, IDEAS/RePEc): transferable VOC shares fostered a busy secondary market.
  [EKA]   K. J. Ekama, "Courting conflict" (Leiden, 2018), ch. 5 "Shares of empire": in Amsterdam "1,143 investors
          together raised f3,679,915", from a servant's f50 to Isaac Le Maire's f85,000 (p.184); "No share papers were
          issued; the account books were the only proof of ownership" and the bookkeeper credited the new owner (p.190);
          "In spite of initial promises, that account was still not closed in 1622" (p.192).
  [EUR]   Euronews, "How a Dutch trading company started the world's first stock exchange" (13 Apr 2025): the charter's
          article 10, "All the residents of these lands may buy shares in this Company", and transfer "through the
          bookkeeper of this chamber"; 1,143 initial investors in Amsterdam (it gives 3,674,945 guilders; Ekama gives
          3,679,915; neither is used on screen).
  [WFA]   Westfries Archief, "The world's oldest share": Pieter Harmensz, city messenger, Enkhuizen chamber, face value
          150 guilders paid in instalments, final payment 9 September 1606, a note of remittance (a receipt), dividends
          noted on the back until 1650, he never sold; found in 2010.
  [BVB]   Beurs van Berlage, history: the city council commissioned Hendrick de Keyser in 1611 to design the exchange
          on the Rokin, where VOC shares were traded.
  [INV]   investor.gov glossary, "Secondary market": "Markets where existing securities are bought and sold." [SEC]
          SEC, private secondary markets: companies raise capital in offerings; in secondary transactions "investors
          sell these securities to other investors".

Ours (labelled): the f1,000 share of the puzzle (f1,400 at 140%, f800 at 80%, f1,625 of dividends at 162.5%:
ep020_checks.py), the f3,000 book entry in the filmed ledger, every drawing and filmed room (illustrations; nobody is a
likeness; nobody speaks), our drawing of a receipt like the Enkhuizen one (not the document), the reading at the end.
Shots: build/cine_1602.py.

    python build/youtube_ep020.py
"""

import cine_1602 as F
from youtube import make

S = lambda art, txt="", lab="", hl=(), size=96, flip=False, **opts: dict(kind="sketch", art=art, opts=opts, label=lab, text=txt,
                                                                         hl=list(hl), size=size, flip=flip)
SC = lambda art, lab="", key=None, **opts: dict(kind="scene", art=art, opts=opts, label=lab, key=key)
CINE = lambda name: dict(kind="cine", shot=F.SHOTS[name])
N = lambda v, label, key=None, **kw: dict(kind="number", value=v, label=label, key=key, **kw)

GDJ = "Gelderblom, de Jong and Jonker"

EP = dict(
    slug="yt-020-voc-money-back",
    title="In 1602, Investors Were Promised Their Money Back in 10 Years. Then the Rules Changed.",
    score="light",
    hook_first=True,
    fx="action",
    held_life=True,
    text_life=True,
    thumb=dict(film_a=dict(shot=F.SHOTS["hook_1143"], dur=12.0, t=10.4, pos="50% 30%", label="Reconstruction",
                           segs=[("In sixteen oh two, one thousand one hundred and forty three people in Amsterdam bought into one new company.", .3, 5.0),
                                 ("The deal: in ten years, it would close its books and hand their money back.", 5.2, 8.6),
                                 ("Ten years later, it didn't.", 8.8, 10.2)]),
               film_b=dict(shot=F.SHOTS["y1612"], dur=11.0, t=9.6, pos="50% 35%", label="Reconstruction",
                           segs=[("Then came sixteen twelve, the year the company was due to be wound up.", .3, 3.6),
                                 ("In July, the States General formally allowed it to ignore the liquidation.", 3.8, 7.2),
                                 ("The capital stayed in the company, for good.", 7.4, 9.6)]),
               big_a="Money back in <span style='color:#D93A12'>10 YEARS</span>?", size_a=100,
               big="<span style='color:#D93A12'>1612</span>: the money stayed", size=100,
               small="1602 to 1612"),
    chapters=[
        dict(title="The promise", art=("ship", dict()), beats=[
            dict(say="In sixteen oh two, one thousand one hundred and forty three people in Amsterdam bought into one new company. The deal: in ten years, it would close its books and hand their money back. Ten years later, it didn't.",
                 show=CINE("hook_1143")),
            dict(say="That broken promise is a big reason a share works the way it does today. You can't hand it back to the company. You can only sell it to someone else. So how did that happen?",
                 shows=[S("scroll", "A broken promise.", "1602 to 1612", ["promise."], 100, title="CHARTER", lines=4, seal="1602"),
                        dict(kind="statement", text="You can't hand it back.", hl=["back."], size=110),
                        SC("handshake", "You can only sell it to someone else", key="someone else", left="SELLER", right="BUYER"),
                        S("bulb", "So how did that happen?", "", ["happen?"], 104, text="?")]),
            dict(say="Before that, Dutch merchants had sent separate expeditions to Asia, eighty ships in seven years. In March sixteen oh two, the government merged them into one company: the Dutch East India Company, known as the VOC.",
                 # 3 Dec: the first cut drew a ship and a globe here and held two static seconds in the opening
                 # minute (0:26, 0:34); now three ports pop in across the sentence and the merge is a paced flow
                 shows=[dict(kind="icons", title=f"80 ships in 7 years, separate expeditions · {GDJ}",
                             items=[("ship", "Amsterdam"), ("ship", "Middelburg"), ("ship", "Rotterdam")], hi=0),
                        dict(kind="flow", title="March 1602", items=[("ship", "Separate ventures"), ("hand", "Merged"), ("bank", "One company: the VOC")])]),
            dict(say="It raised about six point four million guilders. Anyone living in the country could buy in, the charter said. In Amsterdam, stakes ran from a servant's fifty guilders to eighty five thousand.",
                 shows=[N(6.4, f"guilders of capital, 1602 · {GDJ}", key="six point four", dec=1, pre="ƒ", suf=" million"),
                        dict(kind="quote", text="All the residents of these lands may buy shares in this Company.",
                             who="The VOC charter, 1602, article 10 (as quoted by Euronews)", hl=["buy"], size=84),
                        dict(kind="compare", left=("SMALLEST STAKE, AMSTERDAM", "ƒ50"), right=("LARGEST", "ƒ85,000"),
                             note="guilders · Ekama (2018)")]),
            dict(say="The money was paid in four instalments. After ten years, the company was to be wound up and the capital returned. That was the promise.",
                 shows=[SC("split4", "Paid in four instalments", key="four", total="CAPITAL", parts=("1", "2", "3", "4")),
                        SC("calendar", "After ten years: wound up, money back", key="ten years", day="10", month="YEARS", note="MONEY BACK"),
                        dict(kind="statement", text="That was the promise.", hl=["promise."], size=110)]),
        ]),
        dict(title="A line in a book", art=("book", dict(title="CAPITAL")), beats=[
            dict(say="There were no share certificates. Your share was a line in the company's account book, and the book was the only proof you owned it. To sell, you went to the bookkeeper, who moved the amount from your name to the buyer's.",
                 show=CINE("ledger")),
            dict(say="The oldest known VOC share document is a receipt. Pieter Harmensz, a city messenger in Enkhuizen, bought a stake of one hundred and fifty guilders, and made his last payment on the ninth of September, sixteen oh six. On the back, his dividends are noted until sixteen fifty. He never sold.",
                 show=CINE("receipt")),
        ]),
        dict(title="How the price moved", art=("scale", dict(left="1605", right="1606", tip=1)), beats=[
            dict(say="People did sell, though, and the price moved.",
                 shows=[SC("chart", "People sold, and the price moved", key="moved", values=(5, 7, 8, 6, 4, 5), arrow=True)]),
            dict(say="It was quoted in percent of a share's face value. In sixteen oh five, around one hundred and forty percent. A year later, around eighty.",
                 show=CINE("price")),
            dict(say="Here's a puzzle. Say your share had a face value of one thousand guilders. In sixteen oh five, a buyer would pay about fourteen hundred, and in sixteen oh six, about eight hundred. The company still held your thousand. So what changed?",
                 shows=[S("bulb", "Here's a puzzle.", "", ["puzzle."], 104, text="?"),
                        N(1000, "face value of your share, guilders · our example", key="thousand", pre="ƒ"),
                        dict(kind="compare", left=("1605, ABOUT 140%", "ƒ1,400"), right=("1606, ABOUT 80%", "ƒ800"),
                             note=f"our example · prices from {GDJ} (2010)"),
                        SC("bank", "The company still held your ƒ1,000", key="thousand", label="ƒ1,000"),
                        dict(kind="statement", text="So what changed?", hl=["changed?"], size=120)]),
            dict(say="Only what the next buyer would pay. The researchers point to disappointment over dividends, and bad news from Asia.",
                 shows=[dict(kind="statement", text="Only what the next buyer would pay.", hl=["pay."], size=100),
                        SC("letter", f"Dividend disappointment, bad news from Asia ({GDJ})", key="Asia", date="1606", sign="?")]),
            dict(say="In sixteen oh nine, a former director, Isaac Le Maire, bet on the price falling, in what's often called the first bear raid. In February sixteen ten, the authorities banned selling shares you didn't own.",
                 # 3 Dec: the first cut's quietest 6 s window (0.74 at 2:08): each drawing now re-acts on two words
                 shows=[SC("arrows", "1609: a bet on the price falling", key=["director", "falling", "bear raid"], up="", down="BEAR RAID"),
                        SC("stamp", "February 1610: selling shares you don't own, banned", key=["February", "banned", "own"], text="BANNED")]),
        ]),
        dict(title="When the dividends came", art=("parcel", dict(label="MACE", n=3)), beats=[
            dict(say="For years, there was no dividend at all. The first came in August sixteen ten: seventy five percent, which could be taken in mace, a spice. Most shareholders refused payment in kind.",
                 show=CINE("mace")),
            dict(say="From sixteen ten to sixteen twelve, the dividends came to one hundred and sixty two and a half percent of the capital. That's about ten point four million guilders. On your thousand guilder share, one thousand six hundred and twenty five.",
                 shows=[N(162.5, f"dividends, 1610 to 1612, percent of the capital · {GDJ} (2012)", key="sixty two", dec=1, suf="%"),
                        N(10.4, f"guilders, about · {GDJ} (2012)", key="ten point four", dec=1, pre="ƒ", suf=" million"),
                        N(1625, "on a ƒ1,000 share · our arithmetic", key="twenty five", pre="ƒ")]),
        ]),
        dict(title="Ten years later", art=("calendar", dict(day="12", month="JULY", note="1612")), beats=[
            dict(say="Then came sixteen twelve, the year the company was due to be wound up. In July, the States General formally allowed it to ignore the liquidation. The capital stayed in the company, for good.",
                 show=CINE("y1612")),
            dict(say="Historians call it the moment the VOC got a permanent capital. If you wanted your money out, one door was left: find a buyer. As three historians put it, share trading gave investors a very convenient exit option.",
                 shows=[dict(kind="term", term="Permanent capital", text="money that stays in the company, with no date to pay it back."),
                        SC("handshake", "One door left: find a buyer", key="buyer", left="YOU", right="BUYER"),
                        dict(kind="quote", text="Share trading gave investors a very convenient exit option.",
                             who=f"{GDJ} (2010)", hl=["exit"], size=88)]),
            dict(say="The city had already commissioned a building for that trade in sixteen eleven: an exchange on the Rokin, designed by Hendrick de Keyser. And in sixteen twenty two, one historian notes, the promised account still had not been closed.",
                 shows=[SC("bank", "1611: an exchange on the Rokin (Beurs van Berlage)", key="exchange", label="BEURS"),
                        dict(kind="quote", text="In spite of initial promises, that account was still not closed in 1622.",
                             who="K. J. Ekama, Leiden (2018)", hl=["closed"], size=80)]),
        ]),
        dict(title="What a share is today", art=("figures", dict(n=5, hi=2)), beats=[
            dict(say="That is still the deal. A company raises money when it sells new shares, as in an IPO. After that, buying a share on an exchange means buying an existing share from another investor. The company isn't paid again.",
                 show=CINE("today")),
            dict(say="And an ordinary share has no date on which the company hands your money back. You own a slice of a business, and the right to sell that slice to someone else.",
                 shows=[SC("calendar", "No date to pay you back", key="date", day="?", month="NO DATE", note="EVER"),
                        SC("cake", "A slice you can sell", key="sell", slices=8, hi=1)]),
            dict(say="Our reading is that the stock market wasn't designed. It grew out of a promise that was dropped, and people who still needed a way out.",
                 shows=[S("magnifier", "Not designed.", "Our reading", ["designed."], 100, label="?"),
                        dict(kind="statement", text="It grew out of a dropped promise.", hl=["promise."], size=100)]),
            dict(say="This is education, not financial advice. Here's our question for you. If a company promised your money back in ten years and then changed its mind, would you sell, or hold on like Pieter? Tell us in the comments.",
                 shows=[dict(kind="icon", icon="book", label="Education", text="Not financial advice.", hl=["advice."], size=110),
                        S("bulb", "Our question for you.", "", ["question"], 110, text="?"),
                        dict(kind="split", left=("coin", "SELL", "find a buyer"), right=("doc", "HOLD", "like Pieter"), mid="or"),
                        dict(kind="icon", icon="pen", label="Your turn", text="Tell us in the comments.", hl=["comments."], size=100)]),
        ]),
    ],
    description=(
        "In 1602, 1,143 people in Amsterdam bought into one new company. The deal: in ten years it would close its books and hand their money back. Ten years later, it didn't.\n\n"
        "This is the story of the Dutch East India Company (the VOC) and the first public share. There were no share certificates: your share was a line in the company's account book. "
        "We look at the oldest known VOC share document (a receipt for 150 guilders, Enkhuizen, 1606), how the price moved from about 140% of face value in 1605 to about 80% in 1606, "
        "the first bear raid and the 1610 ban, the first dividend (it could be taken in mace, a spice), and July 1612, when the company was allowed to skip the liquidation and keep the capital for good. "
        "That is why, today, you can't hand a share back to the company: you can only sell it to someone else. Our question for you: would you have sold, or held on like Pieter?"
    ),
    sources=[
        (f"{GDJ}, The Formative Years of the Modern Corporation: the VOC, 1602-1623 (ERIM, 2012; JEH 2013)",
         "https://repub.eur.nl/pub/32952/ERS-2012-007-FA.pdf"),
        (f"{GDJ}, An Admiralty for Asia: Isaac le Maire and the corporate governance of the VOC (ERIM, 2010)",
         "https://repub.eur.nl/pub/19907/ERS-2010-026-FA.pdf"),
        ("Gelderblom and Jonker, Completing a Financial Revolution, Amsterdam 1595-1612 (JEH 2004, abstract)",
         "https://ideas.repec.org/a/cup/jechis/v64y2004i03p641-672_00.html"),
        ("K. J. Ekama, Courting conflict, ch. 5 Shares of empire (Leiden, 2018)",
         "https://scholarlypublications.universiteitleiden.nl/access/item%3A2907003/view"),
        ("Euronews, How a Dutch trading company started the world's first stock exchange (13 April 2025)",
         "https://www.euronews.com/2025/04/13/how-a-dutch-trading-company-started-the-worlds-first-stock-exchange"),
        ("Westfries Archief, The world's oldest share", "https://westfriesarchief.nl/historie/thema-s/geld-en-handel/the-oldest-share"),
        ("Beurs van Berlage, history (the 1611 exchange by Hendrick de Keyser)", "https://beursvanberlage.com/visit/history/"),
        ("investor.gov, glossary: secondary market", "https://www.investor.gov/introduction-investing/investing-basics/glossary/secondary-market"),
        ("SEC, private secondary markets", "https://www.sec.gov/resources-small-businesses/capital-raising-building-blocks/private-secondary-markets"),
    ],
    source_note="We drew the filmed scenes ourselves. The Amsterdam streets, the study and the people in them are our reconstructions: nobody's a portrait or a likeness, and nobody speaks. The receipt you see is our drawing of a document like the Enkhuizen one, not the document itself (the Westfries Archief holds the original). Prices are approximate, as the historians give them. The 1,000 guilder share and the book entry are our examples, and we did every multiplication ourselves. We're an educational channel and we aren't affiliated with, or endorsed by, anyone named here.",
    hashtags=["FinanceHistory", "StockMarket", "VOC"],
    tags=["dutch east india company", "VOC shares", "first stock exchange", "first public company", "history of the stock market",
          "amsterdam 1602", "why can't you sell shares back to the company", "permanent capital", "secondary market",
          "first bear raid", "isaac le maire", "oldest share", "investment banking interview", "finance history documentary"],
)

if __name__ == "__main__":
    make(EP)
