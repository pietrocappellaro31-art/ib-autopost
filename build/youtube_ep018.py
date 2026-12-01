"""
YouTube #18 (1 Dec 2026), a documentary day (what-if films alternate with documentaries from 30 Nov): John Law and the
Mississippi Bubble. One share in a French trading company went from about 250 livres in 1718 to about 10,000 in
January 1720, forty times, then fell about 90% in under a year. How, and why couldn't anyone stop it? Made to
docs/production/long-form-standard.md "FIRST" (no subtitles in the picture, at most 5 minutes, EMMA, spark-yellow
thumbnails, library music). Visual plan: build/plans/ep018.md. Calculations: build/plans/ep018_checks.py.

Point of view (ours, labelled "Our reading" on screen): the plan had a real company and a real debt behind it; what
broke it was the promise to hold the share at a fixed price with notes the bank could print. Educational, not advice.

Every figure, sourced (only pages opened in this run, 1 Dec 2026):
  [VEL] Francois R. Velde, "Government Equity and Money: John Law's System in 1720 France", Federal Reserve Bank of
        Chicago WP 2003-31 (30 Nov 2003): General Bank May 1716 (p.10); Royal Bank Dec 1718 (p.12); Louisiana granted
        Aug 1717 (p.13); 200,000 shares at 500L "payable in government bonds (billets d'Etat) at face value" (p.17);
        1719 issues: June 50,000 at 550L, July 50,000 at 1,000L, Sept-Oct 300,000 at 5,000L (p.17); 3,600L 26 Aug
        1719, 5,350L 9 Sept 1719 (p.20); reimbursements ordered 31 Aug 1719, 1,499,839,275 livres (Table 3, p.20);
        a perpetual loan "at 3%" (p.19); "Its CEO also became minister of finance on January 5, 1720" (p.19); during
        1718 around 250L, "peaked at 10,000L in January 1720" (p.44); bank merged into the Company Feb 1720 (p.16,
        p.22); "a fixed price of 9,000L" 5 March 1720 (p.30); "a total capitalization of 4.96bnL" at support prices
        (fn 32, p.29); debt 2,800mL at Louis XIV's death, about equal to output (p.7; fn 4, p.9: output 2800mL);
        notes 2,359.0mL on 30 June 1720 (Table 4, p.25); money stock "multiplied by a factor of 2.6" (p.27); decree
        of 21 May 1720: shares "from 9000L to 5000L", notes "a half of their face value by December 1", "in monthly
        stages" (p.30); "on May 27 the devaluation of May 21 was rescinded" (p.30); Law fired 28 May, recalled 1 June
        (p.31); "Law left France in early December 1720" (p.35); overvaluation "a factor of 2 to 5" (p.1).
  [MDA] Jon Moen, "John Law and the Mississippi Bubble: 1718-1720", Mississippi History Now (MDAH), Oct 2001: born
        Edinburgh, 1671-1729; Company of the West Aug 1717 (Louisiana); in 1719 control of the companies trading with
        China and the East Indies, renamed the Compagnie des Indes, "but most people still called it the Mississippi
        Company"; about 500 livres a share in January 1719; 10,000 by December 1719; 2,000 by September 1720, 1,000
        by December; "the French word millionaire would come into use as a result" (said as "often said").
  [HNO] Erin M. Greenwald, "The Rise and Fall of John Law", Historic New Orleans Collection: "Sentenced to death for
        killing a man in a duel, he had escaped from London's King's Bench prison in the 1690s"; the gaming tables of
        Amsterdam, Genoa, Paris and Venice; trade along rue Quincampoix "spilled over from the Company's share-sales
        office into the street"; controller-general.
  [BRI] Britannica, "John Law": baptized 21 April 1671, Edinburgh; died Venice 21 March 1729; "He died in Venice a poor
        man." Britannica, "Mississippi Bubble" (print article 385600): Banque Generale 1716; Law forced to flee France
        in December 1720.

Ours (labelled): 40 times (10,000 / 250) and 20 times from the 500L issue, "under two years", about one year of output
(2,800 / 2,800), six days (21 to 27 May), about -90% (10,000 to 1,000), the comparison of 4.96bn with 2.8bn (1715
output); the period streets, the study and the banker (reconstructions: no portrait, no likeness, nobody speaks); the
reading at the end. Shots: build/cine_1720.py.

    python build/youtube_ep018.py
"""

import cine_1720 as F
import cine_lib as L
from youtube import make

S = lambda art, txt="", lab="", hl=(), size=96, flip=False, **opts: dict(kind="sketch", art=art, opts=opts, label=lab, text=txt,
                                                                         hl=list(hl), size=size, flip=flip)
SC = lambda art, lab="", key=None, **opts: dict(kind="scene", art=art, opts=opts, label=lab, key=key)
CINE = lambda name: dict(kind="cine", shot=F.SHOTS[name])
N = lambda v, label, key=None, **kw: dict(kind="number", value=v, label=label, key=key, **kw)

EP = dict(
    slug="yt-018-mississippi-bubble",
    title="One Share Went Up 40 Times in Under Two Years. Then It Fell 90%.",
    score="suspense",
    hook_first=True,
    fx="action",
    held_life=True,
    text_life=True,
    thumb=dict(film_a=dict(shot=F.SHOTS["hook_10000"], dur=13.0, t=3.4, pos="50% 40%", label="Reconstruction",
                           segs=[("In seventeen eighteen, one share in a French trading company cost about two hundred and fifty livres.", .3, 4.4),
                                 ("Then, in January seventeen twenty, it sold for ten thousand.", 4.6, 7.0),
                                 ("Forty times more, in under two years.", 7.2, 9.2),
                                 ("So how did it happen, and why couldn't anyone stop the fall?", 9.4, 12.4)]),
               film_b=dict(shot=F.SHOTS["chart_fall"], dur=8.0, t=7.6, pos="60% 45%", label="Sourced prices, approximate",
                           segs=[("From its peak, that's a fall of about ninety percent in under a year.", .3, 4.6)]),
               big_a="<span style='color:#D93A12'>40X</span> in two years", size_a=110,
               big="<span style='color:#D93A12'>40X</span>. Then -90%.", size=104,
               small="Paris, 1720"),
    chapters=[
        dict(title="Up forty times", art=("bubble", dict(label="1720")), beats=[
            dict(say="In seventeen eighteen, one share in a French trading company cost about two hundred and fifty livres. Then, in January seventeen twenty, it sold for ten thousand. Forty times more, in under two years. So how did it happen, and why couldn't anyone stop the fall?",
                 show=CINE("hook_10000")),
            dict(say="The man behind it was a Scot named John Law, born in Edinburgh in sixteen seventy one. In the sixteen nineties, he was sentenced to death in London for killing a man in a duel. He escaped from prison, and spent years at the gaming tables of Europe.",
                 shows=[SC("globe", "Born in Edinburgh, 1671", key="Edinburgh"),
                        SC("scroll", "The 1690s: sentenced to death for a duel", key="duel", title="SENTENCE", lines=4, seal="1690s"),
                        SC("coins", "Years at the gaming tables of Europe", key="gaming", stacks=(2, 5, 8))]),
            dict(say="France, meanwhile, was deep in debt. When Louis the Fourteenth died in seventeen fifteen, the state owed about two point eight billion livres, roughly a whole year of the country's output, by one economist's estimate.",
                 shows=[SC("tower", "France: deep in debt", key="debt", floors=8, crack=True, label="DEBT"),
                        N(2.8, "the state's debt in 1715, about one year of output · Velde, Chicago Fed (2003)", key="output", dec=1, suf=" billion livres")]),
            dict(say="Law had a plan. Swap gold and silver for paper money, and swap the king's debts for shares.",
                 shows=[S("bulb", "A plan.", "", ["plan."], 110, text="!"),
                        SC("seesaw", "Metal for paper. Debts for shares.", key=("paper", "shares"), left="DEBTS", right="SHARES", tip=1)]),
        ]),
        dict(title="A bank and a company", art=("bank", dict(label="1716")), beats=[
            dict(say="In May seventeen sixteen, Law opened a bank in Paris that issued paper notes. In August seventeen seventeen came a trading company with the rights to French Louisiana. Its shares cost five hundred livres, and you paid for them with old government bonds, at face value.",
                 show=CINE("bank_notes")),
            dict(say="So people holding the king's old paper could swap it for a share in a company with a whole colony behind it.",
                 shows=[S("ship", "A whole colony behind it.", "Louisiana", ["colony"], 100)]),
            dict(say="In December seventeen eighteen, the bank became the Royal Bank. In seventeen nineteen, the company took over the companies trading with China and the East Indies, and became the Company of the Indies. Most people still called it the Mississippi Company.",
                 shows=[SC("bank", "December 1718: the Royal Bank", key="Royal", label="ROYAL"),
                        dict(kind="flow", title="1719", items=[("ship", "Company of the West"), ("globe", "China and East Indies trade"), ("bank", "Company of the Indies")]),
                        dict(kind="term", term="Mississippi Company", text="what most people still called it · Mississippi History Now")]),
        ]),
        dict(title="Higher and higher", art=("coins", dict(stacks=(2, 5, 9))), beats=[
            dict(say="Then the company made the king an offer. It lent him the money to repay his creditors, and at the end of August seventeen nineteen, about one and a half billion livres of debt was ordered repaid. On the company's loan, the king paid just three percent a year.",
                 shows=[SC("handshake", "The company and the king", key="offer", left="COMPANY", right="KING"),
                        N(1.5, "royal debt ordered repaid, 31 August 1719 · Velde (2003)", key="repaid", dec=1, pre="about ", suf=" billion livres"),
                        N(3, "a year, on the company's loan to the king · Velde (2003)", key="three", suf="%")]),
            dict(say="To raise the money, it sold new shares. They cost five hundred and fifty livres in June, a thousand in July, and five thousand in the autumn.",
                 shows=[SC("document", "To raise the money: new shares", key="shares", title="NEW SHARES", lines=4, stamp="1719"),
                        dict(kind="timeline", title="New shares, 1719 (livres)", items=[("June", "550"), ("July", "1,000"), ("Autumn", "5,000")])]),
            dict(say="Buyers crowded into the rue Quincampoix in Paris, where the company sold its shares, and the trading spilled into the street. A share fetched three thousand six hundred livres in late August, and five thousand three hundred and fifty in early September.",
                 show=CINE("quincampoix")),
            dict(say="It peaked at about ten thousand in January seventeen twenty. That same month, Law became France's minister of finance.",
                 show=CINE("chart_rise")),
            dict(say="The word millionaire is often said to have caught on in these months.",
                 shows=[dict(kind="term", term="millionaire", text="a word often said to have caught on in 1719 and 1720 · Mississippi History Now")]),
        ]),
        dict(title="Holding the price", art=("scale", dict(left="SHARES", right="NOTES", tip=1)), beats=[
            dict(say="Here's the turn. In February seventeen twenty, the bank was merged into the company. And on the fifth of March, the share was given a fixed price of nine thousand livres.",
                 shows=[S("bulb", "The turn.", "", ["turn."], 110, text="?"),
                        SC("handshake", "February 1720: the bank merged into the company", key="merged", left="BANK", right="COMPANY"),
                        N(9000, "livres: the share's fixed price from 5 March 1720 · Velde (2003)", key="nine thousand")]),
            dict(say="Think about what that means. A fixed price only holds if someone always pays it. Here, the one paying was a bank that could print its own notes.",
                 shows=[S("magnifier", "Our reading.", "", ["reading."], 104, label="?"),
                        SC("scale", "A fixed price needs someone who always pays it", key="always", left="SHARES", right="NOTES", tip=1),
                        SC("goldsmith", "A bank that could print its own notes", key="print", bars=1, notes=9)]),
            dict(say="Banknotes in circulation peaked at about two thousand three hundred and fifty nine million livres, at the end of June seventeen twenty. Velde estimates the money stock grew about two point six times.",
                 show=CINE("printing")),
            dict(say="Now the size of the promise. At that support price, Velde puts the company's value at about four point nine six billion livres. France's yearly output, in his figures, was about two point eight billion.",
                 shows=[SC("scale", "The size of the promise", key="promise", left="COMPANY", right="FRANCE", tip=0),
                        N(4.96, "the company at its support price · Velde (2003)", key="four point", dec=2, pre="about ", suf=" billion livres"),
                        dict(kind="compare", left=("THE COMPANY, AT ITS SUPPORT PRICE", "4.96bn"), right=("FRANCE'S OUTPUT IN A YEAR (1715)", "2.8bn"),
                             note="livres · Velde (2003)")]),
        ]),
        dict(title="How it fell", art=("dominoes", dict(labels=("9,000", "5,000", "2,000", "1,000"))), beats=[
            dict(say="On the twenty first of May, a decree began to cut the share's price in monthly steps, from nine thousand to five thousand livres, and the notes to half their face value by December. Six days later, it was reversed.",
                 show=dict(kind="cine", shot=L.document_shot(style="opinion", head="Federal Reserve Bank of Chicago",
                                                             sub="Velde, Working Paper 2003-31, page 30",
                                                             quote="on May 27 the devaluation of May 21 was rescinded",
                                                             hl=["rescinded"], start=(0, "from nine"), source="Velde (2003), p. 30",
                                                             label="Document", badge_text="Document"))),
            dict(say="Law was dismissed the next day, and brought back within days. But people had seen that the paper could be cut.",
                 shows=[SC("stamp", "28 May: dismissed. 1 June: back.", key="dismissed", text="DISMISSED"),
                        S("magnifier", "The paper could be cut.", "Our reading", ["cut."], 100, label="!")]),
            dict(say="The share slid to about two thousand livres by September, and about one thousand by December.",
                 show=CINE("street_fall")),
            dict(say="From its peak, that's a fall of about ninety percent in under a year.",
                 show=CINE("chart_fall")),
            dict(say="Law left France in early December seventeen twenty. He died in Venice in seventeen twenty nine, a poor man, according to Britannica.",
                 shows=[SC("suitcase", "Early December 1720: Law leaves France", key="left"),
                        SC("calendar", "Venice, 1729: a poor man (Britannica)", key="Venice", day="21", month="MAR", note="1729")]),
        ]),
        dict(title="The lesson", art=("magnifier", dict(label="?")), beats=[
            dict(say="So was it all madness? The economist Francois Velde doesn't think so. He argues the shares were overvalued at the peak, but by about two to five times, not forty.",
                 shows=[dict(kind="statement", text="So was it all madness?", hl=["madness?"], size=110),
                        SC("magnifier", "An economist's view: Velde (2003)", key="Velde", label="?"),
                        dict(kind="compare", left=("THE RISE", "40x"), right=("OVERVALUED, IN VELDE'S VIEW", "2x to 5x"))]),
            dict(say="Our reading is that the plan had a real company and a real debt behind it. What broke it was the promise to hold the price with notes the bank could print. A price held up by printing isn't really a price. It's a promise, and a promise is only as strong as the trust behind it.",
                 shows=[S("ship", "A real company. A real debt.", "Our reading", ["real"], 96),
                        SC("goldsmith", "The promise: hold the price with printed notes", key="print", bars=1, notes=9),
                        dict(kind="statement", text="A price held up by printing isn't really a price.", hl=["printing"], size=86),
                        dict(kind="statement", text="It's a promise. And a promise needs trust.", hl=["trust."], size=92)]),
            dict(say="This is education, not financial advice. Here's our question for you. If you'd held a share at nine thousand livres in March seventeen twenty, would you have swapped it for notes? Tell us in the comments.",
                 shows=[dict(kind="icon", icon="book", label="Education", text="Not financial advice.", hl=["advice."], size=110),
                        S("bulb", "Our question for you.", "", ["question"], 110, text="?"),
                        dict(kind="split", left=("doc", "KEEP THE SHARE", "9,000?"), right=("coin", "TAKE THE NOTES", "9,000?"), mid="or"),
                        dict(kind="icon", icon="pen", label="Your turn", text="Tell us in the comments.", hl=["comments."], size=100)]),
        ]),
    ],
    description=(
        "In 1718 one share in a French trading company cost about 250 livres. By January 1720 it sold for about 10,000. That's forty times more in under two years, and by December 1720 it was back near 1,000.\n\n"
        "This is the story of John Law, a Scot who'd been sentenced to death in London for killing a man in a duel, and who ended up running France's finances. "
        "He opened a bank that issued paper notes, set up a company with the rights to French Louisiana, and let people pay for its shares with the king's old debts. "
        "Then came the turn: in March 1720 the share got a fixed price of 9,000 livres, held up by a bank that could print its own notes. "
        "We follow the prices from the economist François Velde's paper for the Chicago Fed, and we keep our own reading separate from the record. "
        "Our question for you: holding a share at 9,000 in March 1720, would you have swapped it for notes?"
    ),
    sources=[
        ("Velde, Government Equity and Money: John Law's System in 1720 France, Federal Reserve Bank of Chicago WP 2003-31",
         "https://www.chicagofed.org/-/media/publications/working-papers/2003/wp2003-31-pdf.pdf"),
        ("Moen, John Law and the Mississippi Bubble: 1718-1720, Mississippi History Now (MDAH), October 2001",
         "https://mshistory.mdah.ms.gov/issue/john-law-and-the-mississippi-bubble-1718-1720"),
        ("Greenwald, The Rise and Fall of John Law, The Historic New Orleans Collection",
         "https://hnoc.org/publishing/first-draft/the-rise-and-fall-of-john-law"),
        ("Britannica, John Law", "https://www.britannica.com/biography/John-Law"),
        ("Britannica, Mississippi Bubble", "https://www.britannica.com/print/article/385600"),
    ],
    source_note="We drew the filmed scenes ourselves. The Paris street, the banker's study, the people and the price boards "
                "are reconstructions: nobody in them is a portrait or a likeness of a real person, and nobody speaks. Prices "
                "on screen are sourced prints only and are approximate; the lines drawn between them on the charts are not "
                "prices. The multiples, the six days and the fall of about 90% are our own arithmetic. The closing view is "
                "our reading, labelled as such. This channel is educational and isn't affiliated with any body named in it.",
    hashtags=["FinanceHistory", "MississippiBubble", "JohnLaw"],
    tags=["mississippi bubble", "john law", "john law mississippi company", "compagnie des indes", "banque royale",
          "financial bubble history", "1720 bubble", "paper money history", "rue quincampoix", "history of money",
          "stock market bubble", "francois velde", "finance documentary", "investment banking interview"],
)

if __name__ == "__main__":
    make(EP)
