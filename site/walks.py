"""Step-by-step drawings (28 Dec 2026): a number moves through the statements while a line of text says why. Shown above the still drawing on
the most asked questions. The page holds the finished picture and every caption, so it reads without JavaScript; static/move.js plays it.
The numbers are the ones in each question's worked example. check() adds them up again whenever the site is built."""
from html import escape as E

from calc import cents

# panel: (name, [row]); row: (id, label, value, total?)   value is a number of dollars, or a ready string
# step: (rows it shows, the row a number comes from or "", caption)
IS, CF, BS = "Income statement", "Cash flow statement", "Balance sheet"


def three(inc, cf, assets, liab, steps, **k):
    ni, cash = sum(v for _, _, v in inc), sum(v for _, _, v in cf)
    a, l = sum(v for _, _, v in assets), sum(v for _, _, v in liab)
    assert abs(a - l) < 1e-9 and abs(cash - assets[0][2]) < 1e-9, k
    return dict(panels=[(IS, [*inc, ("ni", "Net income", ni, 1)]), (CF, [*cf, ("dc", "Change in cash", cash, 1)]),
                        (BS, [*assets, ("ta", "Assets", a, 1), *liab, ("tl", "Liabilities and equity", l, 1)])], steps=steps, **k)


W = {
    "depreciation-goes-up-by-10": three(
        [("a", "Depreciation", -10), ("b", "Tax saved", 2.5)], [("c", "Net income", -7.5), ("d", "Depreciation, added back", 10)],
        [("e", "Cash", 2.5), ("f", "PP&E", -10)], [("g", "Retained earnings", -7.5)],
        [("a", "", "Start with the income statement. Depreciation is a cost, so profit before tax falls by $10."),
         ("b", "", "A smaller profit means a smaller tax bill. At 25%, that saves $2.50."),
         ("ni", "", "So net income falls by $7.50, not by $10."),
         ("c", "ni", "Net income is the first line of the cash flow statement. Carry it over."),
         ("d", "a", "Nobody paid that $10 in cash, so add it back."),
         ("dc", "", "Cash goes up by $2.50. That is exactly the tax you saved."),
         ("e", "dc", "On the balance sheet, cash is up by the same $2.50."),
         ("f ta", "a", "The machine is worth $10 less. Together, assets are down $7.50."),
         ("g tl", "ni", "Retained earnings fall with net income. Both sides are down $7.50, so it balances.")],
        title="Follow $10 of depreciation"),
    "accounts-receivable-goes-up-by-10": three(
        [("a", "Revenue", 10), ("b", "Tax", -2.5)], [("c", "Net income", 7.5), ("d", "Receivables", -10)],
        [("e", "Cash", -2.5), ("f", "Receivables", 10)], [("g", "Retained earnings", 7.5)],
        [("a", "", "You sell something for $10, and the customer will pay later. The sale counts today."),
         ("b", "", "The tax counts today too: 25% of $10."),
         ("ni", "", "Net income is up $7.50. On paper this is a good day."),
         ("c", "ni", "Carry net income to the cash flow statement."),
         ("d", "a", "But no money came in. Take the unpaid $10 back out."),
         ("dc", "", "Cash is down $2.50. You paid the tax and are still waiting for the customer."),
         ("e", "dc", "On the balance sheet, cash is down $2.50."),
         ("f ta", "a", "The customer owes you $10. That is an asset, so assets are up $7.50 in total."),
         ("g tl", "ni", "Retained earnings rise with net income. Both sides are up $7.50.")],
        title="Follow a $10 sale nobody has paid yet"),
    "accrued-expenses-go-up-by-10": three(
        [("a", "Expense", -10), ("b", "Tax saved", 2.5)], [("c", "Net income", -7.5), ("d", "Accrued expenses", 10)],
        [("e", "Cash", 2.5)], [("f", "Accrued expenses", 10), ("g", "Retained earnings", -7.5)],
        [("a", "", "Your staff worked this month and you pay them next month. The cost counts now."),
         ("b", "", "A lower profit saves $2.50 of tax at 25%."),
         ("ni", "", "Net income is down $7.50."),
         ("c", "ni", "Carry it to the cash flow statement."),
         ("d", "a", "The $10 has not left yet, so add it back."),
         ("dc", "", "Cash is up $2.50 for now."),
         ("e ta", "dc", "Cash is the only asset that moves, so assets are up $2.50."),
         ("f", "a", "You owe your staff $10. That is a liability."),
         ("g tl", "ni", "Retained earnings are down $7.50. Up $10, down $7.50: also $2.50. It balances.")],
        title="Follow $10 of wages you have not paid yet"),
    "asset-write-down-of-10": three(
        [("a", "Write-down", -10), ("b", "Tax saved", 2.5)], [("c", "Net income", -7.5), ("d", "Write-down, added back", 10)],
        [("e", "Cash", 2.5), ("f", "The asset", -10)], [("g", "Retained earnings", -7.5)],
        [("a", "", "Something you own is worth $10 less than you thought. The loss goes through the income statement."),
         ("b", "", "If the tax office accepts the loss, you save $2.50 at 25%."),
         ("ni", "", "Net income is down $7.50."),
         ("c", "ni", "Carry it to the cash flow statement."),
         ("d", "a", "No money left the company, so add the $10 back."),
         ("dc", "", "Cash is up $2.50, the tax you saved."),
         ("e", "dc", "On the balance sheet, cash is up $2.50."),
         ("f ta", "a", "The asset is down $10. Assets fall by $7.50 in total."),
         ("g tl", "ni", "Retained earnings fall by $7.50 as well. It balances.")],
        title="Follow a $10 write-down"),
    "inventory-goes-up-by-10": three(
        [("a", "Nothing sold yet", 0)], [("c", "Net income", 0), ("d", "Inventory", -10)],
        [("e", "Cash", -10), ("f", "Inventory", 10)], [("g", "Retained earnings", 0)],
        [("a ni", "", "You buy $10 of goods and put them on the shelf. Nothing is sold, so there is no cost yet."),
         ("c", "ni", "Net income is zero, so the cash flow statement starts at zero."),
         ("d", "", "But you did pay for the goods. Cash goes out for inventory."),
         ("dc", "", "Cash is down $10."),
         ("e", "dc", "On the balance sheet, cash is down $10."),
         ("f ta", "d", "And there are $10 more goods on the shelf. Assets do not change in total."),
         ("g tl", "ni", "No profit, so retained earnings do not move. The $10 becomes a cost on the day you sell.")],
        title="Follow $10 of goods onto the shelf"),
    "prepaid-expenses-go-up-by-10": three(
        [("a", "Rent used so far", 0)], [("c", "Net income", 0), ("d", "Prepaid rent", -10)],
        [("e", "Cash", -10), ("f", "Prepaid rent", 10)], [("g", "Retained earnings", 0)],
        [("a ni", "", "You pay $10 of rent early. You have not used the office yet, so it is not a cost yet."),
         ("c", "ni", "Net income is zero, so the cash flow statement starts at zero."),
         ("d", "", "The money has left, though."),
         ("dc", "", "Cash is down $10."),
         ("e", "dc", "On the balance sheet, cash is down $10."),
         ("f ta", "d", "The landlord owes you an office. That right is an asset, so the total does not change."),
         ("g tl", "ni", "Retained earnings do not move today. The cost arrives in the months the rent covers.")],
        title="Follow $10 of rent paid early"),
    "company-buys-100-of-equipment": three(
        [("a", "Depreciation, year one", -20), ("b", "Tax saved", 5)], [("p", "Equipment bought", -100), ("c", "Net income", -15), ("d", "Depreciation, added back", 20)],
        [("e", "Cash", -95), ("f", "PP&E", 80)], [("g", "Retained earnings", -15)],
        [("p", "", "Day one. The company pays $100 for a machine. Cash goes out, and profit does not move at all."),
         ("a", "", "One year later. The machine lasts five years, so a fifth of it becomes a cost: $20."),
         ("b", "", "That saves $5 of tax at 25%."),
         ("ni", "", "Net income is down $15."),
         ("c", "ni", "Carry it to the cash flow statement."),
         ("d", "a", "The $20 was not paid again this year, so add it back."),
         ("dc", "", "Since the start, cash is down $95: the $100 machine, less $5 of tax saved."),
         ("e", "dc", "On the balance sheet, cash is down $95."),
         ("f ta", "p", "The machine is still worth $80 on paper. Assets are down $15 in total."),
         ("g tl", "ni", "Retained earnings are down $15 too. It balances.")],
        title="Follow a $100 machine for one year"),
    "company-raises-100-of-debt": three(
        [("a", "Interest, year one", -10), ("b", "Tax saved", 2.5)], [("p", "Debt raised", 100), ("c", "Net income", -7.5)],
        [("e", "Cash", 92.5)], [("f", "Debt", 100), ("g", "Retained earnings", -7.5)],
        [("p", "", "Day one. The company borrows $100. It is a loan, not income, so profit does not move."),
         ("f", "p", "The company now owes $100. That goes under liabilities."),
         ("a", "", "One year later. Interest at 10% costs $10."),
         ("b", "", "Interest lowers the tax bill by $2.50 at 25%."),
         ("ni", "", "Net income is down $7.50."),
         ("c", "ni", "Carry it to the cash flow statement. This time nothing is added back, because interest is paid in cash."),
         ("dc", "", "Cash is up $92.50: the $100 borrowed, less $7.50."),
         ("e ta", "dc", "On the balance sheet, cash and total assets are up $92.50."),
         ("g tl", "ni", "Retained earnings are down $7.50. Debt up $100, less $7.50, is also $92.50.")],
        title="Follow $100 of new debt for one year"),
    "deferred-revenue-walk-through": three(
        [("a", "Revenue, month one", 10), ("b", "Tax", -2.5)], [("p", "Paid in advance", 120), ("c", "Net income", 7.5), ("d", "Revenue already paid for", -10)],
        [("e", "Cash", 117.5)], [("f", "Deferred revenue", 110), ("g", "Retained earnings", 7.5)],
        [("p", "", "Day one. A customer pays $120 for a year. The cash is in, but you have not done the work."),
         ("a", "", "One month later. You have earned one twelfth of it, so $10 becomes revenue."),
         ("b", "", "Tax takes $2.50 of it at 25%."),
         ("ni", "", "Net income is up $7.50."),
         ("c", "ni", "Carry it to the cash flow statement."),
         ("d", "a", "That $10 was already paid on day one. Take it out, or you would count it twice."),
         ("dc", "", "Cash is up $117.50: the $120, less the tax."),
         ("e ta", "dc", "On the balance sheet, cash is up $117.50."),
         ("f", "", "You still owe the customer eleven months of service: $110."),
         ("g tl", "ni", "Retained earnings are up $7.50. $110 and $7.50 make $117.50. It balances.")],
        title="Follow a $120 subscription paid up front"),
    "walk-me-through-a-dcf": dict(
        title="Build a DCF, one number at a time", panels=[
            ("Forecast the cash", [("y1", "Year 1", "$26"), ("y2", "Year 2", "$29"), ("y3", "Year 3", "$32"), ("y4", "Year 4", "$35"), ("y5", "Year 5", "$38")]),
            ("What it is worth today", [("pv", "Years 1 to 5", "$119.1"), ("tv", "After year 5", "$347.2"), ("ev", "Enterprise value", "$466.3", 1)]),
            ("Down to one share", [("e2", "Enterprise value", "$466.3"), ("nd", "Net debt", "\u2212$100"), ("eq", "Equity value", "$366.3", 1), ("px", "Divided by 20 shares", "$18.32", 1)])],
        steps=[("y1", "", "First, forecast the free cash flow: what is left after costs, tax and investment. Year one brings in $26."),
               ("y2 y3 y4 y5", "", "Do the same for each year until the business settles down. Five years here."),
               ("pv", "y5", "Money later is worth less than money now. Discount each year at 10%, and the five years are worth $119.1 today."),
               ("tv", "y5", "The company does not stop after year five. Growing 3% a year forever, the rest is worth $347.2 today."),
               ("ev", "", "Add the two. This is enterprise value: what the whole business is worth."),
               ("e2", "ev", "Now go from the business to its shareholders."),
               ("nd eq", "", "Lenders are paid first, so take off net debt. What is left is equity value."),
               ("px", "eq", "Divide by the number of shares. One share is worth about $18.32.")]),
    "walk-me-through-a-paper-lbo": dict(
        title="Build a paper LBO, one number at a time", panels=[
            ("Day one", [("ev", "Price, 10 x $50", "$500", 1), ("d0", "Debt, 5 x $50", "$250"), ("e0", "The fund's money", "$250")]),
            ("Five years of cash", [("y1", "Year 1", "$18"), ("y2", "Year 2", "$21"), ("y3", "Year 3", "$24"), ("y4", "Year 4", "$27"), ("y5", "Year 5", "$30"), ("fc", "Pays down debt", "$120", 1)]),
            ("The sale", [("xv", "Price, 10 x $70", "$700"), ("d1", "Debt left", "\u2212$130"), ("e1", "The fund gets", "$570", 1), ("mm", "Money back", "2.28x", 1)])],
        steps=[("ev", "", "A fund buys a company with EBITDA of $50. At ten times, the price is $500."),
               ("d0 e0", "", "Half is borrowed. The fund puts in the other half, $250."),
               ("y1", "", "Year one. EBITDA of $54, less depreciation of $10, interest of $20 and 25% tax, leaves $18 of cash."),
               ("y2 y3 y4 y5", "", "EBITDA grows by $4 a year, so the cash grows by $3 a year."),
               ("fc", "", "All of it goes to the lenders. In five years, $120 of debt is gone."),
               ("xv", "", "The fund sells at the same ten times. EBITDA is now $70, so the price is $700."),
               ("d1", "fc", "Of the $250 borrowed, $130 is left. The lenders get that first."),
               ("e1", "", "The fund keeps $570."),
               ("mm", "e0", "It put in $250. That is 2.28 times its money, or about 18% a year.")]),
    "how-do-you-get-from-equity-value-to-enterprise-value": dict(
        title="Walk from equity value to enterprise value", panels=[
            ("The shareholders", [("px", "Share price", "$20"), ("sh", "Diluted shares", "107"), ("eq", "Equity value", "$2,140", 1)]),
            ("Others with a claim", [("db", "Debt", "+$600"), ("pf", "Preferred stock", "+$100"), ("nc", "Noncontrolling interest", "+$50"), ("al", "All claims", "$2,890", 1)]),
            ("Not part of the business", [("ca", "Cash", "\u2212$250"), ("iv", "Stakes in other firms", "\u2212$50"), ("ev", "Enterprise value", "$2,590", 1)])],
        steps=[("px sh", "", "Start with the shareholders: the share price and the diluted number of shares."),
               ("eq", "", "Multiply them. The shares are worth $2,140."),
               ("db", "", "Shareholders are not the only ones with a claim. Lenders come first, so add debt."),
               ("pf nc", "", "Add preferred stock, and the part of a subsidiary that belongs to somebody else."),
               ("al", "eq", "Together, all the claims on the company are worth $2,890."),
               ("ca", "", "A buyer gets the cash in the bank too, so take it off."),
               ("iv", "", "The same goes for stakes in other companies. They are not part of this business."),
               ("ev", "al", "What is left is the business itself: enterprise value of $2,590.")]),
    "walk-me-through-a-merger-model": dict(
        title="Is the deal good for earnings per share?", panels=[
            ("Profit together", [("b", "The buyer", "$250"), ("t", "The target", "+$40"), ("i", "Interest after tax", "\u2212$11.70"), ("ni", "Net income", "$278.30", 1)]),
            ("Shares together", [("s", "The buyer", "100"), ("n", "New shares", "+5.2"), ("sh", "Shares", "105.2", 1)]),
            ("Profit per share", [("x", "Before the deal", "$2.50"), ("y", "After the deal", "$2.65", 1)])],
        steps=[("b s", "", "The buyer earns $250 and has 100 shares."),
               ("x", "b", "So each share earns $2.50 before the deal."),
               ("t", "", "The target earns $40, and the buyer pays $520 for it."),
               ("i", "", "Half the price is borrowed at 6%. After tax, that costs $11.70 a year."),
               ("ni", "", "Together they earn $278.30."),
               ("n sh", "", "The other half is paid with 5.2 new shares, worth $50 each."),
               ("y", "ni", "Divide profit by shares: $2.65. That is more than $2.50, so the deal is accretive.")]),
    "how-do-you-calculate-wacc": dict(
        title="Build a WACC, one part at a time", panels=[
            ("Shareholders", [("ew", "Share of the money", "60%"), ("ec", "Return they want", "12%"), ("ep", "Their part", "7.2%", 1)]),
            ("Lenders", [("dw", "Share of the money", "40%"), ("dc", "Interest", "6%"), ("dt", "After 25% tax", "4.5%"), ("dp", "Their part", "1.8%", 1)]),
            ("Together", [("a", "Shareholders", "7.2%"), ("b", "Lenders", "+1.8%"), ("w", "WACC", "9.0%", 1)])],
        steps=[("ew dw", "", "Who paid for this company? Shareholders put in $600 and lenders $400, so 60% and 40%."),
               ("ec", "", "Shareholders take the most risk, so they want the most: 12% a year."),
               ("ep", "", "60% of 12% is 7.2%."),
               ("dc", "", "Lenders charge 6%."),
               ("dt", "dc", "Interest lowers the tax bill, so it really costs 4.5%."),
               ("dp", "", "40% of 4.5% is 1.8%."),
               ("a", "ep", "Bring the first part over."), ("b", "dp", "And the second."),
               ("w", "", "The company has to earn 9% a year to keep both of them happy.")]),
}
TRY = {"walk-me-through-a-dcf": "dcf", "walk-me-through-a-paper-lbo": "lbo"}


def check():
    near = lambda a, b, e=.051: abs(a - b) < e
    fc = [26, 29, 32, 35, 38]
    assert fc == [round((40 + 4 * k) * .75 + 10 - 12 - 2, 6) for k in range(5)]
    pv, tv = sum(c / 1.1 ** (k + 1) for k, c in enumerate(fc)), 38 * 1.03 / .07 / 1.1 ** 5
    assert near(pv, 119.1) and near(tv, 347.2) and near(pv + tv, 466.3) and near((pv + tv - 100) / 20, 18.32, .006)
    lb = [(54 + 4 * k - 10 - 20) * .75 for k in range(5)]
    assert lb == [18, 21, 24, 27, 30] and sum(lb) == 120 and 700 - (250 - 120) == 570 and 570 / 250 == 2.28 and near((2.28 ** .2 - 1) * 100, 18, .15)
    assert 20 * 107 == 2140 and 2140 + 600 + 100 + 50 == 2890 and 2890 - 250 - 50 == 2590
    assert near(260 * .06 * .75, 11.70, .001) and near(250 + 40 - 11.7, 278.3, .001) and near(260 / 50, 5.2, .001) and near(278.3 / 105.2, 2.65, .006)
    assert near(.6 * 12, 7.2, .001) and near(.4 * 6 * .75, 1.8, .001)
    import questions as Q
    for slug, w in W.items():
        assert slug in Q.load()["qs"], slug
        ids = [r[0] for _, rows in w["panels"] for r in rows]
        seen = []
        assert len(ids) == len(set(ids)), slug
        for show, src, _ in w["steps"]:
            assert not src or src in seen, (slug, src)
            seen += show.split()
        assert sorted(seen) == sorted(ids), (slug, set(ids) ^ set(seen))


def render(slug):
    w = W.get(slug)
    if not w:
        return ""
    at = {i: k for k, (show, _, _) in enumerate(w["steps"], 1) for i in show.split()}
    val = lambda v: v if isinstance(v, str) else cents(v)
    panels = "".join(f'<div class="wk__s"><p class="wk__h"><i>{n}</i>{E(name)}</p><ul>' + "".join(
        f'<li data-i="{r[0]}" data-at="{at[r[0]]}"{" class=\"is-t\"" if len(r) > 3 else ""}><span>{E(r[1])}</span><b>{val(r[2])}</b></li>' for r in rows) + "</ul></div>"
        for n, (name, rows) in enumerate(w["panels"], 1))
    caps = "".join(f'<li{f" data-from=\"{src}\"" if src else ""}>{E(c)}</li>' for _, src, c in w["steps"])
    n = len(w["steps"])
    go = TRY.get(slug, "statements" if w["panels"][0][0] == IS else "")
    more = f'<a class="link" href="/calculators/#{go}">Change the numbers yourself</a>' if go else ""
    return (f'<div class="wk" data-walk role="group" aria-label="{E(w["title"])}, step by step"><p class="wk__k">Step by step</p><h2 class="wk__t">{E(w["title"])}</h2><ol class="wk__c">{caps}</ol>'
            f'<div class="wk__do"><button class="btn" type="button" data-play>Play</button><button type="button" data-back>Back</button><button type="button" data-next>Next</button><p data-n>{n} of {n}</p></div><div class="wk__p">{panels}</div>{more}</div>')
