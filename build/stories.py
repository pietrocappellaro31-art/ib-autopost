"""
Daily Story: question of the day, for @investmentbankinginterviews.

One 1080x1920 JPEG per day. Each story answers yesterday's question at the
top and asks today's below, so the stories read as a chain and a viewer has a
reason to come back tomorrow. The API cannot add polls or other stickers, so
the image carries everything on its own.

Safe zones: Instagram's story UI covers roughly the top and bottom 12.5%, so
everything sits between y=250 and y=1650, with 84px side margins.

    python build/stories.py            render every story in STORIES
    python build/stories.py 2026-11-04 render one day
"""

import pathlib
import sys

from playwright.sync_api import sync_playwright

from motion import CSS, FONTS, HANDLE

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "images"

# date (Eastern) -> (question, answer). Every answer is worked through; no
# figures beyond the ones in the question.
STORIES = {
    "2026-11-04": ("A company issues $100 of debt. What changes on the balance sheet?",
                   "Cash goes up $100 on the asset side and debt goes up $100 on the liability side. "
                   "It balances, and nothing hits the income statement until interest is paid."),
    "2026-11-05": ("Can a company run negative working capital and still be healthy?",
                   "Yes. Retailers and subscription businesses often collect cash before they pay "
                   "suppliers or deliver, so payables and deferred revenue fund the business."),
    "2026-11-06": ("Why do you add back depreciation on the cash flow statement?",
                   "It's a non-cash expense. It reduced net income, but no cash left the business."),
    "2026-11-07": ("Which is usually higher: the cost of equity or the cost of debt?",
                   "The cost of equity. Shareholders are paid last and carry more risk, and interest "
                   "on debt is tax-deductible."),
    "2026-11-08": ("A company buys back shares with its cash. What happens to enterprise value?",
                   "In theory, nothing. Cash falls, and equity value falls by the same amount."),
    "2026-11-09": ("Why can't you use P/E for a company with negative earnings?",
                   "A negative P/E means nothing. Use EV/Revenue, or EV/EBITDA if EBITDA is positive."),
    "2026-11-10": ("Interest expense rises by $10 and the tax rate is 25%. What happens to net income?",
                   "It falls by $7.50. Interest is deductible, so tax falls by $2.50."),
    "2026-11-11": ("Can enterprise value be lower than equity value?",
                   "Yes. When a company holds more cash than debt, net cash is subtracted, so EV ends up below equity value."),
    "2026-11-12": ("A company buys a $100 machine. Is that an expense on the income statement?",
                   "Not on the day it buys it. It's capitalised as PP&E and expensed over time as depreciation."),
    "2026-11-13": ("What does debt to EBITDA tell a lender?",
                   "Roughly how many years of EBITDA it would take to repay the debt, before interest, tax, capex and everything else."),
    "2026-11-14": ("A company borrows $100 and keeps the cash. What happens to enterprise value?",
                   "Nothing. Debt rises by $100 and cash rises by $100, so they cancel."),
    "2026-11-15": ("Why does WACC use the market value of equity, not book value?",
                   "Book equity reflects history. Market value reflects what investors would need to be paid today."),
    "2026-11-16": ("Accounts receivable goes up by $20. What happens to cash?",
                   "Cash from operations falls by $20. The sale was booked, but the customer hasn't paid yet."),
    "2026-11-19": ("A company prepays $12 for a year of insurance. Is that an expense today?",
                   "No. It's a prepaid asset, expensed at $1 a month as the cover is used."),
    "2026-11-20": ("Can a profitable company run out of cash?",
                   "Yes. Profit is booked when sales are made, but cash arrives when customers pay, and capex and inventory use cash too."),
    "2026-11-21": ("Who carries more risk: a senior secured lender or a subordinated lender?",
                   "The subordinated lender. It's repaid only after senior lenders are paid in full, so it charges a higher rate."),
    "2026-11-22": ("A company's share price doubles. What happens to its enterprise value?",
                   "It rises by the same dollar amount as equity value. Debt and cash don't change."),
    "2026-11-23": ("Why isn't EBITDA the same as cash flow?",
                   "It leaves out tax, interest, capex and changes in working capital, and all of them use real cash."),
    "2026-11-24": ("What is a 'turn' of leverage?",
                   "Debt equal to 1 times EBITDA. With $100 of EBITDA and $400 of debt, a company is levered 4 turns."),
    "2026-11-25": ("What does a P/E of 20 tell you?",
                   "Investors pay $20 for each $1 of annual earnings. Flip it and the earnings yield is 5%."),
    "2026-11-26": ("Does depreciation affect cash?",
                   "Not directly, it's a non-cash expense. But it lowers taxable income, so at a 25% tax rate $10 of depreciation saves $2.50 of tax."),
    "2026-11-27": ("Why does equity cost more than debt?",
                   "Shareholders are paid last and get no fixed return, so they ask for more. Interest is also tax deductible, which makes debt cheaper still."),
    "2026-11-28": ("A company has $50 of EBITDA and trades at 8x. What's its enterprise value?",
                   "$400. Enterprise value is the multiple times EBITDA: 8 x $50."),
    "2026-11-29": ("Inventory goes up by $10. What happens to the three statements?",
                   "Net income doesn't change. Cash falls $10 on the cash flow statement and inventory rises $10 on the balance sheet, so it still balances."),
    "2026-11-30": ("A company pays a $10 dividend. What happens to the balance sheet?",
                   "Cash falls $10 and retained earnings fall $10, so both sides drop by the same amount. Net income doesn't change."),
    "2026-12-01": ("Revenue is $200 and the gross margin is 40%. What's gross profit?",
                   "$80. Gross profit is revenue times gross margin: 40% x $200."),
    "2026-12-02": ("Why does a DCF to enterprise value use unlevered free cash flow?",
                   "It's the cash available to lenders and shareholders together, before interest, so it matches WACC, which prices both."),
    "2026-12-03": ("A $100 bond pays a 6% coupon. How much interest does it pay each year?",
                   "$6. The coupon is a percentage of face value: 6% x $100."),
    "2026-12-04": ("Net income is $40m and there are 20m shares. What's EPS?",
                   "$2. Earnings per share is net income divided by shares: $40m / 20m."),
    "2026-12-05": ("Why does an acquisition create goodwill?",
                   "The buyer pays more than the fair value of the target's identifiable net assets. The excess is booked as goodwill."),
    "2026-12-06": ("Equity value is $500, debt is $200 and cash is $50. What's enterprise value?",
                   "$650. Equity value plus debt minus cash: $500 + $200 - $50."),
    "2026-12-07": ("What's the difference between EBIT and EBITDA?",
                   "EBITDA adds back depreciation and amortisation. EBIT is after them, so EBIT is lower whenever a company has D&A."),
    "2026-12-08": ("EBIT is $100 and the tax rate is 25%. What's NOPAT?",
                   "$75. NOPAT is EBIT times 1 minus the tax rate: $100 x 75%."),
    "2026-12-09": ("Accounts payable goes up by $15. What happens to cash?",
                   "Cash from operations rises by $15. The cost was booked, but the supplier hasn't been paid yet."),
    "2026-12-10": ("What does it mean when a deal is 'accretive'?",
                   "The buyer's earnings per share go up after the acquisition. If EPS goes down, the deal is dilutive."),
    "2026-12-11": ("Cash from operations is $80 and capex is $30. What's free cash flow?",
                   "$50. Free cash flow is cash from operations minus capex: $80 - $30."),
    "2026-12-12": ("Revenue is $500 and EBITDA is $100. What's the EBITDA margin?",
                   "20%. EBITDA margin is EBITDA divided by revenue: $100 / $500."),
    "2026-12-13": ("What's the difference between a strategic buyer and a financial buyer?",
                   "A strategic buyer is a company in a related business and can often pay more for synergies. A financial buyer, like a private equity fund, buys to sell later and uses debt to lift its return."),
    "2026-12-14": ("Revenue grows from $100 to $125. What's the growth rate?",
                   "25%. Growth is the change divided by the starting value: $25 / $100."),
    "2026-12-15": ("Why does a DCF discount future cash flows?",
                   "A dollar today is worth more than a dollar later: it can be invested now, and the later dollar is less certain. Discounting turns future cash into today's value."),
    "2026-12-16": ("A share trades at $30 and EPS is $2. What's the P/E?",
                   "15x. P/E is the share price divided by earnings per share: $30 / $2."),
    "2026-12-17": ("What is working capital?",
                   "Current assets minus current liabilities. In a model it's usually receivables and inventory less payables: the cash tied up in running the business day to day."),
}

PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>{css}
.sf{{position:absolute;left:84px;right:84px;top:250px;bottom:270px;display:flex;flex-direction:column}}
.ans{{background:rgba(94,200,180,.1);border:3px solid rgba(94,200,180,.45);border-radius:26px;padding:30px 34px}}
.ans .q{{font-size:32px;line-height:1.35;opacity:.65;margin-top:12px}}
.ans .a{{font-size:38px;line-height:1.35;font-weight:500;margin-top:14px}}
</style></head><body><div class="f">
<div class="sf">
 <div style="display:flex;justify-content:space-between;align-items:baseline">
  <div style="display:flex;align-items:baseline;gap:20px">
   <span style="font-family:Serif;font-weight:700;font-size:52px;letter-spacing:-.03em">IB<span class="r">.</span></span>
   <span class="lbl">Question of the day</span></div>
  <span class="lbl">{day}</span></div>
 {answer}
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center">
  <div class="num r" style="font-size:150px;line-height:.9">Q.</div>
  <h1 style="font-size:{qsize}px;margin-top:26px">{question}</h1>
 </div>
 <div style="display:flex;justify-content:space-between;align-items:center">
  <span class="lbl" style="color:#5EC8B4;opacity:1;white-space:nowrap">Answer in tomorrow&rsquo;s story</span>
  </div>
</div></div></body></html>"""

CHECK = """() => {
  const bad = [];
  document.querySelectorAll('.sf *').forEach(n => {
    if (!n.childNodes.length) return;
    const r = n.getBoundingClientRect();
    if (r.width && (r.left < 83 || r.right > 997 || r.top < 249 || r.bottom > 1651))
      bad.push(`${n.tagName} ${Math.round(r.left)},${Math.round(r.top)} to ${Math.round(r.right)},${Math.round(r.bottom)}`);
  });
  return bad;
}"""


def html_for(day):
    import datetime as dt
    d = dt.date.fromisoformat(day)
    question, _ = STORIES[day]
    prev = (d - dt.timedelta(days=1)).isoformat()
    answer = ""
    if prev in STORIES:
        pq, pa = STORIES[prev]
        answer = (f'<div class="ans" style="margin-top:56px"><span class="lbl" style="color:#5EC8B4;opacity:1">'
                  f"Yesterday&rsquo;s answer</span><div class=\"q\">{pq}</div><div class=\"a\">{pa}</div></div>")
    qsize = 84 if len(question) < 70 else 76
    css = CSS.replace("FONTS/", f"{FONTS.resolve()}/")
    return PAGE.format(css=css, day=f"{d:%a} {d.day} {d:%b}", answer=answer, question=question,
                       qsize=qsize, handle=HANDLE)


def render(days):
    OUT.mkdir(exist_ok=True)
    work = HERE / "out" / "stories"
    work.mkdir(parents=True, exist_ok=True)
    files = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        pg = browser.new_page(viewport={"width": 1080, "height": 1920})
        for day in days:
            src = work / f"{day}.html"
            src.write_text(html_for(day))
            pg.goto(src.resolve().as_uri())
            pg.evaluate("Promise.all([400, 500, 600].map(w => document.fonts.load(w + ' 40px Sans')).concat([document.fonts.load(\"700 40px 'Serif'\")]))")
            if pg.evaluate("[...document.fonts].filter(f => f.status === 'loaded').length") < 4:
                raise RuntimeError("brand fonts did not load")
            bad = pg.evaluate(CHECK)
            if bad:
                raise RuntimeError(f"{day}: outside the story safe zone: {bad}")
            out = OUT / f"story-{day}.jpg"
            out.write_bytes(pg.screenshot(type="jpeg", quality=92,
                                          clip={"x": 0, "y": 0, "width": 1080, "height": 1920}))
            files.append(out)
            print(f"  {out.name}")
        browser.close()
    return files


if __name__ == "__main__":
    render(sys.argv[1:] or sorted(STORIES))
