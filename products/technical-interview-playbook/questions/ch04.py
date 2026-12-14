"""Chapter 4: Mergers and acquisitions (69 questions on the site).
Batch 6 (13 Dec 2026): 4.1 to 4.50 (why companies buy, the deal process, accretion and dilution, synergies, purchase
accounting incl. the deferred tax liability on write-ups promised by 1.35 and 1.48, paying for the deal).
Batch 7 (13 Dec 2026): 4.51 to 4.69, Chapter 4 complete (tax structures, building the merger model, carve-outs,
spin-offs and stakes, private equity buyers and strategics).
Every number is asserted in checks/check_ch04.py. Conventions: 25% tax rate unless a question says otherwise.
4.11 is printed in the free sample and keeps the sample's wording; 4.15 is the breakeven follow-up the sample promises.
Fields: id, lvl, part, q, a, walk, fu (follow-up), trap, note (region or assumption note)."""

CHAPTER = dict(n=4, title="Mergers and acquisitions", planned=69,
               intro="M&A questions test whether you can follow a deal from both sides of the table. Know why buyers "
                     "buy and sellers sell, run an accretion and dilution test in your head, say what synergies are "
                     "really worth, build goodwill from a purchase price, and explain how the way a deal is paid for "
                     "changes the answer.")

IS, CF, BS = "Income statement", "Cash flow statement", "Balance sheet"
A = "Why companies buy and sell"
B = "The deal process"
C = "Accretion and dilution"
D = "Synergies"
E = "Purchase accounting"
F = "Paying for the deal"
G = "Tax structures"
H = "Building the merger model"
I = "Carve-outs, spin-offs and stakes"
J = "Private equity buyers and strategics"

Q = [
    # ---------------- Part A: why companies buy and sell ----------------
    dict(id="4.1", lvl="BASIC", part=A,
         q="Why would a company buy another company?",
         a="Because it believes the combined business is worth more than the two apart, by more than the premium it "
           "pays. The usual reasons: growth it cannot get fast enough on its own (new markets, customers or "
           "products), cost savings from combining overlapping functions, buying a technology or a team instead of "
           "building it, gaining scale or bargaining power with suppliers, and filling a gap in the product range. "
           "Sometimes it is defensive: buying a rival before a competitor does. Financial buyers buy for a different "
           "reason: to earn a return on their fund through operational improvement, debt and a later exit.",
         fu="Which reason should an interviewer trust least? Pure size or \"diversification\". Shareholders can "
            "diversify themselves by owning both shares, so a buyer that pays a premium for it alone usually "
            "destroys value."),
    dict(id="4.2", lvl="BASIC", part=A,
         q="Why do so many acquisitions fail to create value for the buyer?",
         a="Usually because the buyer pays too much. Competition in an auction pushes the price up, and the winner "
           "is often the bidder with the most optimistic view. On top of that, synergies arrive later and smaller "
           "than planned, integration costs more than budgeted, key people and customers leave, and management time "
           "goes into the merger instead of the business. The target's shareholders, who collect the premium on day "
           "one, are the clearest winners.",
         trap="Blaming \"culture\" alone. It matters, but the number an interviewer wants to hear about is the price "
              "paid against the value of realistic synergies. See 4.25."),
    dict(id="4.3", lvl="BASIC", part=A,
         q="Why would a company sell itself, or sell one of its divisions?",
         a="A whole company sells when its owners want liquidity (a founder retiring, a private equity fund reaching "
           "the end of its life), when a buyer can offer more than the company is worth on its own, or when it lacks "
           "the scale or capital to compete. A division is sold when it no longer fits the strategy, needs "
           "investment the parent will not give it, or would be worth more to an owner who specialises in it. "
           "Selling it also lets the parent pay down debt, return cash or refocus, and can lift the parent's "
           "multiple if the market was discounting a complicated group.",
         fu="What is the alternative to a sale for a division? A spin-off: the parent hands the division's shares to "
            "its own shareholders, so no cash comes in, but in many countries it can be tax-free to the parent and "
            "its shareholders."),
    dict(id="4.4", lvl="BASIC", part=A,
         q="What is the difference between a merger and an acquisition?",
         a="In an acquisition one company buys another and is clearly in control afterwards: its management runs the "
           "business and its shareholders own most of the combined company. In a merger, two companies of similar "
           "size combine and their shareholders share ownership more evenly, often with board seats split between "
           "them. Legally the line is blurrier: most deals are structured as one company acquiring the other, and "
           "the accounting always names an acquirer, even in a so-called merger of equals.",
         fu="Why does the accounting need an acquirer? Because only the target's assets are revalued to fair value "
            "and only the target's purchase creates goodwill. The acquirer is usually the side whose shareholders "
            "end up with the larger stake and whose management runs the combined company."),
    dict(id="4.5", lvl="BASIC", part=A,
         q="What is a control premium? A target's unaffected share price is $40 and a buyer offers $50.",
         a="It is the amount above the market price that a buyer pays to gain control of a company. Shareholders "
           "will not sell at the market price, because that price is what one more small stake is worth; control "
           "gives the buyer the cash flows, the strategy and the right to make the changes that create synergies. "
           "Here the premium is $50 / $40 − 1 = 25%. Always measure it against the unaffected price, before any "
           "rumour of the deal moved the shares. See 3.27.",
         fu="Where does the premium come from economically? From the synergies and changes the buyer expects to "
            "make. A buyer that pays a premium larger than the value of those changes transfers wealth from its own "
            "shareholders to the target's."),

    # ---------------- Part B: the deal process ----------------
    dict(id="4.6", lvl="BASIC", part=B,
         q="Walk me through a sell-side M&A process.",
         a="A typical auction runs in four stages. Preparation: the bank and the company agree the story, build a "
           "model, write a short anonymous teaser and a longer confidential information memorandum (the CIM), and "
           "draw up a list of likely buyers. First round: buyers sign a non-disclosure agreement, receive the CIM "
           "and submit non-binding indications of interest with a price range. Second round: a shortlist gets "
           "management presentations, access to the data room and site visits, does due diligence, and marks up "
           "the draft purchase agreement; then they submit binding bids. Signing and closing: the seller picks a "
           "winner, negotiates the final agreement and signs, and the deal closes once approvals and other "
           "conditions are met.",
         fu="What does the bank do on the buy side instead? It helps its client value the target, plan the "
            "bid and financing, run due diligence with the other advisers, and negotiate the price and terms."),
    dict(id="4.7", lvl="INTERMEDIATE", part=B,
         q="When would a seller run a broad auction, and when would it talk to only one or two buyers?",
         a="A broad auction, with many buyers contacted, maximises competition and so usually the price, and shows "
           "the board it tested the market. The costs: it takes longer, it is harder to keep confidential, and "
           "employees, customers and competitors may hear about it. A targeted auction with a handful of likely "
           "buyers keeps most of the competition with less disruption. A negotiated sale with one buyer is fastest "
           "and most confidential, and suits a situation with one obvious buyer or one that made an attractive "
           "approach, but the seller has less proof it got the best price.",
         fu="How can a board with one bidder still show it got a good price? With a go-shop period after signing, "
            "during which it may look for higher offers, and with a fairness opinion. See 4.8."),
    dict(id="4.8", lvl="INTERMEDIATE", part=B,
         q="What is a fairness opinion?",
         a="A letter from a financial adviser to a company's board saying that, in the adviser's opinion, the price "
           "in a deal is fair, from a financial point of view, to the shareholders (or, for a buyer, that the price "
           "it pays is fair to the company). It is backed by the valuation work: comps, precedents, a DCF and often "
           "premiums paid. Boards use it to show they made an informed decision. It is not a statement that the "
           "price is the highest available or that shareholders should vote for the deal.",
         fu="Why are fairness opinions sometimes criticised? Because the adviser giving the opinion is often also "
            "paid a success fee if the deal closes. Some boards hire a second, independent adviser for that "
            "reason."),
    dict(id="4.9", lvl="ADVANCED", part=B,
         q="What has to happen between signing and closing?",
         a="The conditions in the agreement must be met. The main ones: antitrust clearance (in the US a filing "
           "under the HSR Act and a waiting period, usually 30 days; in the UK the CMA; in the EU the European "
           "Commission for deals above its thresholds) and, in some sectors, foreign investment or national "
           "security reviews; approval by the target's shareholders for a public company; the buyer's financing; "
           "and no material adverse change in the target's business. Meanwhile the target agrees to run the "
           "business normally and not to solicit other bids, subject to its board's fiduciary duties.",
         note="Approval thresholds differ by structure. A UK scheme of arrangement needs 75% by value of the shares "
              "voted, a majority in number of the holders who vote, and the court's sanction. A UK takeover offer "
              "needs acceptances above 50% for control, and 90% of the shares it relates to before the buyer can "
              "squeeze out the rest. A US merger usually needs a majority of the outstanding shares, or a tender "
              "offer followed by a merger."),

    # ---------------- Part C: accretion and dilution ----------------
    dict(id="4.10", lvl="BASIC", part=C,
         q="What do accretive and dilutive mean? A buyer's standalone EPS is $2.00 and its pro forma EPS after a deal "
           "is $2.10.",
         a="A deal is accretive if the buyer's earnings per share after the deal are higher than they would have "
           "been without it, and dilutive if they are lower. Here pro forma EPS of $2.10 against standalone EPS of "
           "$2.00 is 5% accretive. To test a deal, add the target's net income to the buyer's, adjust for the cost "
           "of paying for it (interest on new debt, interest lost on cash used, new shares issued) and for deal "
           "effects such as synergies and new amortisation, then divide by the new share count.",
         fu="Why do buyers care, if accretion does not prove a deal creates value? Because EPS is what many "
            "investors and analysts track, and a dilutive deal needs a convincing explanation. See 4.17."),
    dict(id="4.11", lvl="INTERMEDIATE", part=C,
         q="Buyer: net income $100, 50 shares, share price $20. Target: net income $20. The buyer pays $300 entirely "
           "in new stock. Accretive or dilutive?",
         a="New shares = 300 / 20 = 15. Pro forma EPS = (100 + 20) / 65 = $1.846 versus standalone $2.00. Dilutive by "
           "about 7.7%. The reason: the buyer trades at 10x earnings (a 10% earnings yield) and pays 15x for the "
           "target (a 6.7% yield), so each new share buys less earnings than the average existing share.",
         fu="How much in synergies would you need to break even? See 4.15."),
    dict(id="4.12", lvl="INTERMEDIATE", part=C,
         q="Same deal as 4.11, but the buyer pays the $300 from its own cash, which was earning 2% interest before "
           "tax. Accretive or dilutive?",
         a="Accretive. The buyer gives up $300 × 2% = $6 of interest income, or $4.50 after tax. Pro forma net income "
           "= $100 + $20 − $4.50 = $115.50, and no new shares are issued, so pro forma EPS = $115.50 / 50 = $2.31 "
           "against $2.00: 15.5% accretive. Cash is the cheapest way to pay, because the interest it earns is low.",
         trap="Forgetting the lost interest on the cash. It is a real cost of paying in cash, even if it is small."),
    dict(id="4.13", lvl="INTERMEDIATE", part=C,
         q="Same deal again, now funded with $300 of new debt at 6%.",
         a="Interest = $300 × 6% = $18 before tax, $13.50 after tax. Pro forma net income = $100 + $20 − $13.50 = "
           "$106.50, still over 50 shares: pro forma EPS = $2.13, 6.5% accretive. Debt costs more than cash but much "
           "less than stock here, so the answer sits between 4.12 and 4.11.",
         fu="Is the debt-funded deal better for shareholders than the stock deal? Not necessarily. The buyer now "
            "carries more risk, and its share price and credit rating may react. EPS does not capture that."),
    dict(id="4.14", lvl="ADVANCED", part=C,
         q="Is there a quick way to tell whether a deal will be accretive without building the pro forma income "
           "statement?",
         a="Yes: compare the target's earnings yield at the purchase price with the after-tax cost of each source of "
           "funds. The target's yield is its net income over the price paid: $20 / $300 = 6.7%. The cost of stock is "
           "the buyer's own earnings yield, EPS over share price: $2.00 / $20 = 10%. The after-tax cost of debt is "
           "6% × (1 − 25%) = 4.5%, and the after-tax cost of cash is 2% × (1 − 25%) = 1.5%. If the target's yield "
           "is above the weighted cost of the funding, the deal is accretive; below it, dilutive. That is why the "
           "stock deal in 4.11 was dilutive and the cash and debt deals in 4.12 and 4.13 were accretive.",
         trap="Using the pre-tax cost of debt. Interest is deductible, so compare the target's after-tax earnings "
              "with the after-tax cost of debt.",
         note="The shortcut ignores synergies, new amortisation from purchase accounting and fees. Add those "
              "before you trust it."),
    dict(id="4.15", lvl="INTERMEDIATE", part=C,
         q="In the all-stock deal in 4.11, how much in synergies would make the deal break even on EPS?",
         a="Break even means pro forma EPS back at the standalone $2.00. With 65 shares, pro forma net income must be "
           "65 × $2.00 = $130. The combined companies earn $120, so the deal needs $10 of synergies after tax. At a "
           "25% tax rate that is $10 / (1 − 25%) = about $13.33 of synergies before tax.",
         fu="Is that a lot? Compare it with the target: $10 after tax is half of the target's whole net income, so "
            "the buyer would need to be very confident in its cost savings.",
         trap="Solving for synergies before tax directly. Synergies reach net income after tax, so gross them up at "
              "the end."),
    dict(id="4.16", lvl="ADVANCED", part=C,
         q="Same deal as 4.11, paid half in new stock and half with new debt at 6%. Accretive or dilutive?",
         a="Slightly dilutive. Stock of $150 at $20 means 7.5 new shares. Debt of $150 at 6% costs $9 of interest, "
           "$6.75 after tax. Pro forma EPS = ($100 + $20 − $6.75) / 57.5 = $113.25 / 57.5 = about $1.97, against "
           "$2.00: dilutive by about 1.5%. The shortcut in 4.14 agrees: the weighted cost of funding is half of 10% "
           "plus half of 4.5% = 7.25%, above the target's 6.7% yield.",
         fu="What mix of stock and debt would break even with no synergies? The weighted cost must equal 6.7%, which "
            "happens at roughly 40% stock and 60% debt. Check it in the pro forma model, because the yield is "
            "rounded."),
    dict(id="4.17", lvl="BASIC", part=C,
         q="Does an accretive deal create value for shareholders?",
         a="Not necessarily. Accretion only says EPS goes up in the first years. A buyer with a high P/E can make "
           "almost any all-stock deal accretive, and a cash-rich buyer can make almost any deal accretive because "
           "its cash earns so little, but neither proves the price was right. A deal creates value only if what the "
           "buyer gets (the target's standalone value plus realistic synergies) is worth more than what it pays, "
           "including the premium and fees. A dilutive deal can create value if the target grows faster or brings "
           "a strategic asset.",
         trap="Saying \"accretive, so it's a good deal\". Interviewers ask this question to hear you separate EPS "
              "from value."),
    dict(id="4.18", lvl="INTERMEDIATE", part=C,
         q="In the 4.11 deal, purchase accounting writes up the target's intangible assets by $40, amortised over "
           "ten years. What happens to pro forma EPS?",
         a="The write-up adds $40 / 10 = $4 of amortisation a year before tax, $3 after tax. Pro forma net income "
           "falls from $120 to $117, so pro forma EPS = $117 / 65 = $1.80, now 10% dilutive instead of about 7.7%. "
           "New depreciation from fixed asset write-ups works the same way. That is why the purchase price "
           "allocation matters for the accretion test. See 4.33.",
         fu="Why might the buyer also show the deal excluding that amortisation? Because the charge is non-cash and "
            "comes from the accounting for the deal itself. Many companies quote an adjusted or cash EPS that adds "
            "it back. See 4.21."),
    dict(id="4.19", lvl="INTERMEDIATE", part=C,
         q="A buyer trades at 20x earnings and pays 15x earnings for a target, all in stock. Is the deal accretive?",
         a="Yes, before synergies, fees and new amortisation. In an all-stock deal, a buyer with a higher P/E than "
           "the P/E it pays gets more earnings per share issued than each of its existing shares earns. Check it: "
           "the buyer earns $100 on 100 shares at $20 (EPS $1.00, P/E 20x) and pays 15x for a target earning $20, "
           "so $300 in stock, which is 15 new shares. Pro forma EPS = $120 / 115 = about $1.04: about 4.3% "
           "accretive. Flip the multiples, as in 4.11, and the deal turns dilutive.",
         trap="Comparing the buyer's P/E with the target's own trading P/E. The test uses the P/E the buyer pays, "
              "including the premium."),
    dict(id="4.20", lvl="ADVANCED", part=C,
         q="Take the 4.11 deal with $16 of run-rate cost synergies a year before tax, half achieved in year one and "
           "all in year two. Assume earnings are otherwise flat. What happens to EPS?",
         a="Year one: synergies of $8 before tax, $6 after tax, so pro forma EPS = ($120 + $6) / 65 = about $1.94, "
           "still dilutive by about 3.1%. Year two: the full $16, or $12 after tax, gives ($120 + $12) / 65 = about "
           "$2.03, accretive by about 1.5%. That is the common pattern: dilutive at first, accretive once synergies "
           "arrive. One-off integration costs in year one would make that year worse.",
         fu="Which year do investors focus on? Usually the first full year after closing and the year synergies "
            "reach their run-rate, which is why deal announcements often say the deal is \"accretive in year "
            "two\"."),
    dict(id="4.21", lvl="INTERMEDIATE", part=C,
         q="Which earnings should you use in an accretion and dilution analysis?",
         a="Usually forward earnings, the next one or two years of consensus or management estimates, because the "
           "deal affects future earnings, not past ones. Many buyers also show an adjusted EPS that excludes one-off "
           "deal costs and the amortisation of intangibles created by the deal, since both are non-cash or "
           "non-recurring. Be consistent: use the same definition of earnings for buyer and target, include "
           "synergies and their costs on a stated timeline, and say which EPS you show.",
         trap="Mixing the buyer's adjusted EPS with the target's reported EPS. The comparison only works on the same "
              "basis."),
    dict(id="4.22", lvl="ADVANCED", part=C,
         q="In the all-stock deal in 4.11, what share of the combined company do the target's shareholders own, and "
           "how does that compare with what they contribute?",
         a="They receive 15 of the 65 shares, so they own 15 / 65 = about 23.1% of the combined company. They "
           "contribute $20 of the $120 of combined net income, about 16.7%. The buyer's shareholders keep about 76.9% "
           "while contributing about 83.3%. That gap is the dilution from 4.11 seen another way: the target's "
           "holders get a bigger slice of ownership than of earnings because the buyer paid a premium in stock. "
           "Comparing ownership with contribution is called a contribution analysis.",
         fu="When is a contribution analysis most used? In mergers of near equals, to argue over the exchange ratio "
            "using revenue, EBITDA, net income and equity value contributions side by side."),

    # ---------------- Part D: synergies ----------------
    dict(id="4.23", lvl="BASIC", part=D,
         q="What are the two kinds of synergies, and which do buyers trust more?",
         a="Cost synergies come from cutting overlap: one head office instead of two, combined procurement, closing "
           "duplicate sites, merged sales and IT. Revenue synergies come from selling more: cross-selling each "
           "other's products, entering new markets through the other's distribution, pricing power. Cost synergies "
           "are trusted more, because they are largely in the buyer's control. Revenue synergies depend on "
           "customers behaving differently, so buyers and investors usually discount them heavily or leave them out "
           "of the price.",
         fu="What are dis-synergies? Losses the deal causes: customers who leave because they do not want to depend "
            "on one supplier, staff departures, and costs such as retention bonuses or new systems."),
    dict(id="4.24", lvl="INTERMEDIATE", part=D,
         q="A buyer expects $30 a year of run-rate cost synergies before tax, with one-off integration costs of $40 "
           "before tax. How would you value them? Use a 9% discount rate and no growth.",
         a="Tax-affect them and capitalise them. After tax the synergies are $30 × (1 − 25%) = $22.50 a year. As a "
           "perpetuity at 9%, that is $22.50 / 9% = $250. The integration costs are $40 × (1 − 25%) = $30 after tax, "
           "so the net value is $250 − $30 = $220. A quicker market shortcut is to apply the buyer's EBITDA "
           "multiple: at 8.0x, $30 of EBITDA synergies is worth $240 before integration costs.",
         fu="How would you make the valuation more realistic? Phase the synergies in over two or three years, "
            "discount each year, and put the integration costs in the years they are spent. Both moves lower the "
            "value."),
    dict(id="4.25", lvl="ADVANCED", part=D,
         q="The target in 4.24 had an unaffected equity value of $1,000 and the buyer paid a 30% premium. Who gains "
           "from the deal?",
         a="The premium is $1,000 × 30% = $300. The net synergies are worth $220. So the buyer paid $80 more than the "
           "value it expects to create, and, before anything else, its shareholders lose about $80 of value while "
           "the target's shareholders gain the whole $300 premium. The rule: a buyer creates value for its own "
           "shareholders only if the premium plus fees is less than the value of the synergies it can realistically "
           "deliver.",
         trap="Saying the deal is fine because synergies are large. The question is always synergies against the "
              "premium paid for them."),
    dict(id="4.26", lvl="INTERMEDIATE", part=D,
         q="Why are synergies slower and more expensive to deliver than the announcement suggests?",
         a="Because they need real changes: contracts with notice periods, sites that take time to close, systems "
           "that must be merged, people who must be consulted or let go under local employment rules. Each step "
           "costs money before it saves any: severance, lease exits, IT projects and adviser fees. Meanwhile "
           "competitors use the disruption to win customers and staff. So synergies usually build over two or three "
           "years, and a careful model phases them and sets the one-off costs against them.",
         note="Consultation rules for job cuts are generally longer and more formal in the UK and much of continental "
              "Europe than in the US, which slows cost synergies there."),
    dict(id="4.27", lvl="INTERMEDIATE", part=D,
         q="A deal promises $50 of revenue synergies at a 30% EBITDA margin, and separately $15 of cost synergies. "
           "Which is worth more?",
         a="On paper they are equal: $50 × 30% = $15 of EBITDA from the revenue synergies, the same as the $15 of cost "
           "synergies. In practice the cost synergies are worth more, because they are more certain and arrive "
           "sooner. Revenue synergies also need investment (sales effort, working capital) and depend on customers "
           "choosing to buy more. Most buyers value them with a large haircut or not at all.",
         trap="Counting revenue synergies at the full revenue figure. Only the profit they add matters, and only the "
              "part you believe."),
    dict(id="4.28", lvl="BASIC", part=D,
         q="Should a buyer pay the seller for the synergies?",
         a="As little as it can. The synergies exist only because of the combination, so the buyer argues they belong "
           "to it. In practice competition forces it to share some of them through the premium: a buyer with larger "
           "synergies can outbid one with smaller ones and still create value. The negotiation is over how much of "
           "the synergy value moves to the seller. If all of it does, the buyer's shareholders gain nothing.",
         fu="Why can a strategic buyer often outbid a private equity firm? Because it can count synergies a financial "
            "buyer does not have. See 3.26."),

    # ---------------- Part E: purchase accounting ----------------
    dict(id="4.29", lvl="BASIC", part=E,
         q="A buyer pays $1,000 for all of a target's equity. The target's book value of equity is $600, it has no "
           "goodwill on its balance sheet, and its assets and liabilities are at fair value. How much goodwill is "
           "created?",
         a="Goodwill is the purchase price above the fair value of the identifiable net assets acquired: $1,000 − "
           "$600 = $400. It goes on the buyer's consolidated balance sheet as an asset, and the target's own "
           "shareholders' equity disappears in consolidation, replaced by the price the buyer paid.",
         fu="What if the target already had goodwill? It is written off and the calculation is redone without it. "
            "See 4.36."),
    dict(id="4.30", lvl="INTERMEDIATE", part=E,
         q="Same deal, but the target's PP&E is worth $100 more than its book value and the buyer identifies $150 of "
           "intangible assets (customer relationships and technology) that were not on the target's books. Ignore "
           "tax. What is goodwill now?",
         a="Under purchase accounting (ASC 805 in the US, IFRS 3 elsewhere) the buyer records the target's assets "
           "and liabilities at fair value, including intangibles the target built itself and never recorded. The "
           "identifiable net assets become $600 + $100 + $150 = $850, so goodwill = $1,000 − $850 = $150. Write-ups "
           "move part of the premium out of goodwill into assets that are depreciated or amortised.",
         fu="Why does that matter? Write-ups are depreciated or amortised and reduce future earnings; goodwill is "
            "not amortised under US GAAP for public companies or IFRS. See 4.33."),
    dict(id="4.31", lvl="ADVANCED", part=E,
         q="Now include tax. The deal is a stock purchase, so the target's tax basis in its assets does not change. "
           "How does that affect goodwill?",
         a="The write-ups raise the book value of the assets by $250, but the tax basis stays the same, so future book "
           "depreciation and amortisation will exceed tax deductions. That creates a deferred tax liability of 25% × "
           "$250 = $62.50. The identifiable net assets are therefore $600 + $250 − $62.50 = $787.50, and goodwill = "
           "$1,000 − $787.50 = $212.50. This is the deferred tax liability promised in 1.35 and 1.48: it raises "
           "goodwill by exactly its own amount.",
         fu="When is there no new deferred tax liability? When the tax basis is stepped up too, as in an asset "
            "purchase or an election that treats a share purchase as an asset purchase for tax. Then the write-ups "
            "are deductible, book and tax basis match, and goodwill may itself be tax-deductible.",
         trap="Adding the deferred tax liability to net assets. It is a liability, so it reduces the net assets "
              "acquired and increases goodwill."),
    dict(id="4.32", lvl="ADVANCED", part=E,
         q="The $100 PP&E write-up from 4.31 is depreciated over ten years. Walk through the statements in year one "
           "after the deal.",
         a="The extra book depreciation is $100 / 10 = $10 a year, but tax depreciation is unchanged, so cash tax does "
           "not change. The deferred tax liability unwinds by 25% × $10 = $2.50 a year, and cash is unaffected.",
         walk=[(IS, "Depreciation up $10, pre-tax income down $10. Book tax expense falls $2.50, so net income falls "
                    "$7.50."),
               (CF, "Net income down $7.50, add back $10 of depreciation, and the $2.50 fall in the deferred tax "
                    "liability is a use of cash: −$7.50 + $10 − $2.50 = $0. Cash from operations is unchanged, "
                    "because cash tax is unchanged."),
               (BS, "PP&E down $10. Deferred tax liability down $2.50 and retained earnings down $7.50, so "
                    "liabilities and equity fall $10. Balanced.")],
         fu="After ten years? The write-up is fully depreciated and the $25 of deferred tax liability on it has "
            "unwound to zero."),
    dict(id="4.33", lvl="INTERMEDIATE", part=E,
         q="Why might a buyer care whether $250 of the purchase price is allocated to goodwill or to customer "
           "relationships amortised over ten years?",
         a="Because the two hit earnings differently. Goodwill is not amortised under IFRS or US GAAP for public "
           "companies; it is only tested for impairment (see 1.49). Customer relationships are amortised: $250 / 10 "
           "= $25 a year before tax, $18.75 after tax, which lowers reported EPS every year for ten years. Cash flow "
           "is the same either way in a stock deal, because neither charge is deductible for tax. So the purchase "
           "price allocation, done with valuation advisers and the auditors, changes reported earnings, not value.",
         note="UK companies reporting under FRS 102 amortise goodwill over its useful life, no more than ten years "
              "if the life cannot be reliably estimated. US private companies may elect to amortise goodwill over "
              "ten years or less. In a US asset purchase, tax rules amortise goodwill and most intangibles over 15 "
              "years for tax."),
    dict(id="4.34", lvl="INTERMEDIATE", part=E,
         q="Two years after the deal the buyer writes down $50 of goodwill. The goodwill is not deductible for tax. "
           "Walk through the statements.",
         a="An impairment is a non-cash charge. Because this goodwill is not deductible, there is no tax saving.",
         walk=[(IS, "Impairment charge of $50. No tax effect, so net income falls $50."),
               (CF, "Net income down $50, add back the $50 non-cash impairment: cash from operations unchanged."),
               (BS, "Goodwill down $50, so assets fall $50. Retained earnings down $50. Balanced.")],
         fu="What does an impairment tell investors? That the buyer now expects less from the acquisition than it "
            "paid for. It does not change cash, but it is an admission that the price was too high.",
         trap="Applying the 25% tax rate out of habit. Goodwill from a stock deal is usually not deductible, so the "
              "full charge hits net income."),
    dict(id="4.35", lvl="INTERMEDIATE", part=E,
         q="A buyer pays $500 for a company whose identifiable net assets have a fair value of $560. What happens?",
         a="This is a bargain purchase, sometimes called negative goodwill. The accounting rules first require the "
           "buyer to recheck that every asset and liability has been identified and measured correctly, because a "
           "price below net asset value is unusual. If the gap remains, the buyer records no goodwill and books a "
           "gain of $560 − $500 = $60 in its income statement on the acquisition date.",
         fu="When do bargain purchases happen? In forced sales: a distressed seller, a regulator-driven disposal, or "
            "a business that will need restructuring costs the fair values do not capture."),
    dict(id="4.36", lvl="INTERMEDIATE", part=E,
         q="A buyer pays $1,000 for a target with $600 of book equity, of which $100 is goodwill from the target's "
           "own past deals. Assume no other write-ups. What goodwill does the buyer record?",
         a="The target's old goodwill is not an identifiable asset, so it is written off and replaced. Identifiable "
           "net assets are $600 − $100 = $500, so the new goodwill is $1,000 − $500 = $500. The same applies to the "
           "target's existing deferred taxes on old acquisitions and any other balances that only arose from its "
           "earlier purchase accounting: they are remeasured at the new deal.",
         trap="Leaving the old goodwill in and getting $400. Goodwill is always recalculated from scratch for the "
              "new owner."),
    dict(id="4.37", lvl="INTERMEDIATE", part=E,
         q="A buyer with $3,000 of assets, $1,800 of liabilities and $1,200 of equity pays $1,000 in cash for a "
           "target with $900 of assets and $300 of liabilities, all at fair value. Combine the balance sheets.",
         a="The target's net assets are $600, so goodwill is $1,000 − $600 = $400. The target's equity is eliminated; "
           "the buyer's equity is unchanged because it paid cash.",
         walk=[("Assets", "$3,000 − $1,000 of cash paid + $900 of target assets + $400 of goodwill = $3,300."),
               ("Liabilities", "$1,800 + $300 of target liabilities = $2,100."),
               ("Equity", "The buyer's $1,200 only. $2,100 + $1,200 = $3,300, so it balances.")],
         fu="What if the buyer bought only 80% of the target? It still consolidates all of the target's assets and "
            "liabilities and records a noncontrolling interest in equity for the 20% it does not own. See 1.64."),
    dict(id="4.38", lvl="INTERMEDIATE", part=E,
         q="Same deal as 4.37, but the buyer funds the $1,000 with new debt, or alternatively with new shares. What "
           "changes?",
         a="Only the funding side. With debt: no cash leaves, so assets are $3,000 + $900 + $400 = $4,300, "
           "liabilities $1,800 + $300 + $1,000 = $3,100, and equity stays $1,200. With stock: assets are again "
           "$4,300, liabilities $2,100, and equity rises by the $1,000 of new shares to $2,200. Goodwill is $400 in "
           "every case: it depends on the price paid, not on how it was funded.",
         trap="Thinking the funding changes goodwill. It changes the buyer's leverage and share count, not the "
              "purchase price allocation."),
    dict(id="4.39", lvl="INTERMEDIATE", part=E,
         q="The buyer pays $20 of advisory fees and $10 of fees to arrange $500 of five-year acquisition debt. How "
           "is each treated?",
         a="Advisory and other deal costs are expensed when incurred under both US GAAP and IFRS; they are not part "
           "of the purchase price and do not create goodwill. Assuming they are not deductible for tax, as is often "
           "the case, net income falls $20. Fees to raise debt are capitalised: they reduce the carrying amount of "
           "the debt and are spread over its life through interest expense, roughly $10 / 5 = $2 a year. Costs of "
           "issuing new shares reduce the proceeds recorded in equity and never touch the income statement.",
         fu="Why do these distinctions matter in a merger model? Because the advisory fees are a one-off charge in "
            "the closing year, while the financing fees add to interest expense every year and so to the dilution "
            "test."),
    dict(id="4.40", lvl="ADVANCED", part=E,
         q="Purchase accounting writes up the target's inventory by $30, and all of it is sold in the first year "
           "after the deal. The deal is a stock purchase. Walk through the statements.",
         a="Inventory is recorded at fair value, roughly its selling price less the costs and a fair profit on "
           "selling it, so the first sales after closing carry a higher cost of goods sold and a lower margin. Tax is unaffected because the tax "
           "basis did not change, so the $7.50 deferred tax liability created on the write-up unwinds.",
         walk=[(IS, "Cost of goods sold up $30, pre-tax income down $30. Book tax expense falls $7.50, so net income "
                    "falls $22.50."),
               (CF, "Net income down $22.50. The $30 fall in inventory is a source of cash and the $7.50 fall in the "
                    "deferred tax liability a use: −$22.50 + $30 − $7.50 = $0. No change in cash."),
               (BS, "Inventory down $30. Deferred tax liability down $7.50 and retained earnings down $22.50. "
                    "Balanced.")],
         fu="Why do buyers often exclude this charge from adjusted earnings? Because it happens once, right after "
            "closing, and says nothing about the margins the business will earn afterwards."),

    # ---------------- Part F: paying for the deal ----------------
    dict(id="4.41", lvl="BASIC", part=F,
         q="How does a buyer decide whether to pay in cash, stock or a mix?",
         a="It weighs cost, capacity and risk. Cash on hand is cheapest but limited. Debt is cheaper than stock after "
           "tax, but adds leverage and may hurt the credit rating. Stock costs nothing in cash but dilutes "
           "ownership and is expensive if the buyer's shares trade at a low multiple. A buyer that thinks its own "
           "shares are overvalued prefers paying in stock; one that thinks they are cheap prefers cash. Stock also "
           "shares the risk with the seller: if the deal disappoints, the seller's new shares fall too. Size "
           "matters: a very large deal often needs stock because no reasonable amount of debt can fund it.",
         fu="What does the market read into an all-stock offer? Sometimes that the buyer thinks its own shares are "
            "fully priced, which is one reason buyer share prices often fall more on stock deals."),
    dict(id="4.42", lvl="BASIC", part=F,
         q="Why might a seller prefer cash, and why might it prefer stock?",
         a="Cash gives certainty: the value is fixed and the seller can walk away. Stock lets the seller share in the "
           "upside of the combined company and its synergies, which matters if it believes in the combination, and "
           "it can defer tax: a qualifying share-for-share deal usually lets shareholders delay the tax on their gain "
           "until they sell the new shares, while cash is taxed now. Against stock: the seller takes on the buyer's "
           "risks, and its value moves with the buyer's share price until closing. See 4.44.",
         note="The tax deferral comes from the reorganisation rules in the US and share-for-share exchange relief in "
              "the UK; each has conditions, so the structure is settled with tax advisers."),
    dict(id="4.43", lvl="BASIC", part=F,
         q="A buyer offers $50 a share in stock for a target with 40 shares outstanding. The buyer's shares trade at "
           "$25. What is the exchange ratio, and how many new shares are issued?",
         a="The exchange ratio is the number of buyer shares each target share receives: $50 / $25 = 2.0. The buyer "
           "issues 40 × 2.0 = 80 new shares, worth 80 × $25 = $2,000, which is the equity purchase price of 40 × $50.",
         fu="Is that the final share count? Only if the target has no options or other dilutive securities. With "
            "them, count diluted target shares at the offer price first. See 4.45."),
    dict(id="4.44", lvl="INTERMEDIATE", part=F,
         q="Between signing and closing in 4.43, the buyer's share price falls 10% to $22.50. What does the target's "
           "shareholder receive under a fixed exchange ratio and under a fixed price?",
         a="With a fixed exchange ratio, each target share still gets 2.0 buyer shares, now worth 2.0 × $22.50 = $45: "
           "the seller bears the fall, and the total deal value drops to $1,800. With a fixed price (a floating "
           "exchange ratio), each target share still gets $50 of stock, so the ratio rises to $50 / $22.50 = about "
           "2.22 and the buyer issues about 88.9 shares instead of 80: the buyer bears the fall through extra "
           "dilution.",
         fu="How do the two sides split that risk? With a collar: the ratio or the price is fixed only within a band "
            "around the signing price, and outside it the other mechanism takes over or a side may walk away.",
         trap="Saying a fixed exchange ratio protects the seller. It fixes the number of shares, not their value."),
    dict(id="4.45", lvl="INTERMEDIATE", part=F,
         q="A target's unaffected share price is $40. The buyer offers $50 a share. The target has 40 basic shares, 4 "
           "options with a $25 strike, $400 of net debt and $250 of EBITDA. What are the premium, the equity "
           "purchase price, the transaction value and the multiple paid?",
         a="The premium is $50 / $40 − 1 = 25%. Count diluted shares at the offer price, because that is the price at "
           "which the options will be settled: the options bring in 4 × $25 = $100, which buys back $100 / $50 = 2 "
           "shares, so 2 net new shares and 42 diluted shares. The equity purchase price is 42 × $50 = $2,100. Add "
           "net debt for a transaction value of $2,100 + $400 = $2,500, which is $2,500 / $250 = 10.0x EBITDA.",
         trap="Counting the options at the unaffected price. The buyer pays the offer price, so the treasury stock "
              "method uses the offer price. See 2.17 and 2.49."),
    dict(id="4.46", lvl="INTERMEDIATE", part=F,
         q="Build the sources and uses for the deal in 4.45. The target's $400 of net debt is $500 of debt less $100 "
           "of cash, the debt must be refinanced, and fees are $50. The buyer raises $1,200 of new debt and issues "
           "$1,000 of new stock.",
         a="Uses are what the money pays for: $2,100 to buy the equity, $500 to refinance the target's debt and $50 "
           "of fees, $2,650 in total. Sources must equal uses: $1,200 of new debt, $1,000 of new stock, the "
           "target's $100 of cash, and the balance of $350 from the buyer's own cash. $1,200 + $1,000 + $100 + $350 "
           "= $2,650.",
         fu="Why include the target's cash as a source? Because the buyer gets it at closing and can use it to fund "
            "the deal, less whatever the business needs to keep running.",
         trap="Leaving out the refinanced debt. The headline equity price is not what the buyer has to fund."),
    dict(id="4.47", lvl="INTERMEDIATE", part=F,
         q="After a deal, the combined company's EBITDA is $500. The buyer already has $900 of net debt and wants to "
           "stay at or below 3.0x net debt to EBITDA. How much new debt can it use to fund the deal?",
         a="At 3.0x, total net debt can be up to 3.0 × $500 = $1,500. With $900 already in place, the buyer can add "
           "about $1,500 − $900 = $600 of net debt; the rest of the price must come from cash or stock. Lenders and "
           "rating agencies also look at interest cover, free cash flow and how quickly the buyer can pay the debt "
           "down, so a buyer may borrow more at first if it commits to a deleveraging plan.",
         fu="Why include the target's EBITDA in the ratio? Because the debt will be serviced by the combined "
            "company. Lenders will often give credit for some of the synergies too, but less than the buyer "
            "claims."),
    dict(id="4.48", lvl="ADVANCED", part=F,
         q="A buyer pays $800 at closing plus an earn-out of up to $200 if the target hits an EBITDA target in two "
           "years. The earn-out's fair value at closing is $120. How is it accounted for, and why use one?",
         a="The purchase price includes the earn-out at its fair value at closing, so the consideration is $800 + "
           "$120 = $920, and goodwill is measured from that. If the earn-out is a liability to be paid in cash, it "
           "is remeasured each period, and changes go through the income statement, not goodwill: if the full $200 "
           "becomes likely, the buyer records an $80 expense. Earn-outs bridge a valuation gap: the seller believes "
           "in a forecast the buyer doubts, so part of the price is paid only if it happens, up to $1,000 in total.",
         fu="What do earn-outs often lead to? Disputes over how the target was run after closing, because the buyer "
            "now controls the business whose results decide the payment."),
    dict(id="4.49", lvl="INTERMEDIATE", part=F,
         q="What is a hostile takeover, and how can a target defend itself?",
         a="A takeover pursued without the support of the target's board, usually by going directly to "
           "shareholders with a tender offer or by trying to replace the board through a proxy fight. In the US, "
           "targets can defend themselves with a shareholder rights plan (a poison pill, which dilutes a buyer that "
           "crosses an ownership threshold), a staggered board, finding a friendlier buyer (a white knight), or "
           "showing shareholders the offer undervalues the company.",
         note="In the UK the Takeover Code restricts defences: once an offer is expected, the target's board may "
              "not take action that could frustrate it, such as issuing shares or selling key assets, without "
              "shareholder approval. Defence in the UK is mostly about arguing value and finding a better offer."),
    dict(id="4.50", lvl="ADVANCED", part=F,
         q="What deal protections can a buyer negotiate? A buyer agrees a $60 termination fee on a deal with an "
           "equity value of $2,000.",
         a="The common ones are a no-shop clause (the target may not look for other bids), matching rights (the buyer "
           "can match a better offer), and a termination fee the target pays if it walks away for a superior offer. "
           "Here the fee is $60 / $2,000 = 3.0% of equity value. Protections must leave the target's board a "
           "fiduciary out, so it can still accept a genuinely better offer. A reverse termination fee works the "
           "other way: the buyer pays it if the deal fails for its reasons, such as financing or regulatory "
           "approval.",
         note="In the UK, the Takeover Code generally prohibits the target from agreeing break fees or other deal "
              "protections with a bidder, with limited exceptions, so these terms are mainly a US practice."),

    # ---------------- Part G: tax structures ----------------
    dict(id="4.51", lvl="BASIC", part=G,
         q="What is the difference between a stock deal and an asset deal?",
         a="In a stock deal (a share purchase) the buyer buys the shares of the company that owns the business, so it "
           "takes the whole legal entity: every asset, every contract and every liability, including ones nobody "
           "knows about yet. In an asset deal the buyer picks the assets and liabilities it wants and leaves the rest "
           "behind. Asset deals give the buyer more protection and, in the US, a higher tax basis in what it buys; "
           "stock deals are simpler, because contracts, licences and employees usually stay where they are, and "
           "sellers generally prefer them for tax reasons. See 4.54.",
         fu="Why are asset deals harder to execute? Each asset and contract must be transferred on its own, and "
            "counterparties may have to consent, so a business with many contracts or permits is slow to move "
            "asset by asset."),
    dict(id="4.52", lvl="INTERMEDIATE", part=G,
         q="A US buyer pays $1,000 for a business in an asset deal. The tax basis of the assets was $600. What is the "
           "step-up worth to the buyer? Tax deductions on goodwill and intangibles run over 15 years; use a 10% "
           "discount rate.",
         a="The buyer's tax basis becomes the $1,000 it paid, a step-up of $400. Assume all of it is goodwill and "
           "intangibles, deducted evenly over 15 years: $400 / 15 = about $26.67 of deductions a year, which saves "
           "25% of that, about $6.67 of tax a year. At 10%, 15 years of $6.67 is worth about $50.71 today (an "
           "annuity factor of about 7.61). That is real cash, which is why buyers prefer asset deals and will pay something for one.",
         fu="Would the answer change if part of the step-up went to equipment? Yes: equipment is depreciated over "
            "fewer years, so the tax saving comes sooner and is worth more today.",
         note="The 15-year period is the US rule for acquired goodwill and most intangibles. In the UK, tax relief "
              "for acquired goodwill is restricted and depends on what else is bought with it, so the step-up is "
              "worth less and matters less in negotiations."),
    dict(id="4.53", lvl="ADVANCED", part=G,
         q="What are a 338(h)(10) election and a 336(e) election, and why do they exist?",
         a="They are US tax elections that let a deal be a stock purchase legally but an asset purchase for tax. The "
           "buyer keeps the simplicity of buying shares (contracts and permits stay with the company) and still "
           "gets the stepped-up tax basis of 4.52. A 338(h)(10) election is made jointly by buyer and seller when "
           "the target is an S corporation or a subsidiary of a corporate group, and the buyer is a corporation. A "
           "336(e) election works in a similar way but is made by the seller and the target, so it can be used when "
           "the buyer is not a corporation, for example some private equity structures. In both, the seller is "
           "taxed as if it had sold assets.",
         fu="When does the seller agree? When the deemed asset sale costs it little extra tax, as with an S "
            "corporation, which has only one layer of tax, or a parent whose basis in the subsidiary's shares is "
            "close to the subsidiary's basis in its assets. Otherwise the buyer has to pay the seller for the "
            "extra tax.",
         trap="Saying a 338(h)(10) election works for any target. It does not apply to a standalone C corporation "
              "owned by individuals or funds."),
    dict(id="4.54", lvl="ADVANCED", part=G,
         q="Shareholders own a US C corporation through shares with a tax basis of $200. The company's assets have a "
           "tax basis of $600 and a buyer offers $1,000. Use 25% for the company's tax and 20% for the "
           "shareholders' tax on gains. What do the shareholders keep in a stock sale and in an asset sale?",
         a="Stock sale: the shareholders sell their shares for $1,000, a gain of $800, and pay 20% tax of $160, "
           "keeping $840. Asset sale: the company sells its assets for $1,000, a gain of $400, and pays $100 of "
           "tax. It distributes the remaining $900 to its shareholders, who have a $700 gain and pay $140, keeping "
           "$760. The asset sale costs them $80, because the gain is taxed twice. To leave them as well off, the "
           "buyer would have to pay about $133.33 more, since each extra dollar is also taxed twice and only $0.60 "
           "of it reaches the shareholders. The step-up is worth only about $50.71 to the buyer (4.52), plus about "
           "$16.90 on the extra price, so C corporations are usually sold as stock.",
         fu="Why is an S corporation different? It is generally taxed once, at the shareholder level, so an asset "
            "sale or a 338(h)(10) election costs its owners little and the buyer gets the step-up almost for free.",
         note="The US federal corporate rate is 21%; 25% is the book's convention. The point does not depend on the "
              "rate: in a C corporation, an asset sale adds a second layer of tax.",
         trap="Treating the step-up as free money for the buyer. Someone pays for it: in a C corporation it is the "
              "seller, through the extra layer of tax."),
    dict(id="4.55", lvl="ADVANCED", part=G,
         q="A US target has $200 of tax losses (NOLs) and an equity value of $500. After the buyer acquires it, how "
           "quickly can the losses be used? Assume the long-term tax-exempt rate is 3.5%.",
         a="An ownership change (more than 50 percentage points over three years) triggers Section 382, which caps "
           "the losses used each year at the target's equity value just before the deal times the long-term "
           "tax-exempt rate, a rate the IRS publishes each month. Here the cap is $500 × 3.5% = $17.50 a year, so "
           "using $200 takes about 11.4 years. Each year's use saves $17.50 × 25% = $4.375 of tax. Spread over that "
           "long, the losses are worth far less to the buyer than their face value suggests. See 3.58 for valuing "
           "them and 1.37 for the 80% limit that applies on top.",
         fu="Why does the law cap them at all? To stop companies buying loss-making shells only to use their "
            "losses against the buyer's own profits.",
         note="UK rules also restrict losses after a change of ownership, mainly where the nature of the trade "
              "changes significantly within a set period, so the losses of a UK target are diligenced in the same "
              "way."),
    dict(id="4.56", lvl="INTERMEDIATE", part=G,
         q="What taxes do a buyer and a seller face in a UK deal? A buyer acquires the shares of a UK company for "
           "£200m.",
         a="On a share purchase the buyer pays stamp duty of 0.5% of the price, here £1m. On an asset purchase there "
           "is no stamp duty on the shares, but the buyer pays Stamp Duty Land Tax on any land and buildings in "
           "England and Northern Ireland, or the Scottish and Welsh equivalents, often at higher rates than 0.5%. "
           "On the seller's side, a company selling a trading subsidiary in which it has held at least 10% for at "
           "least 12 months is usually exempt from tax on the gain under the Substantial Shareholding Exemption, "
           "which is a strong reason for UK corporate sellers to sell shares rather than assets.",
         fu="Why would a buyer still ask for an asset deal in the UK? To leave behind liabilities it does not want, "
            "for example in a distressed business, even though the tax case is weaker than in the US."),

    # ---------------- Part H: building the merger model ----------------
    dict(id="4.57", lvl="BASIC", part=H,
         q="Walk me through a merger model.",
         a="First, the assumptions: the purchase price and premium, how it is paid for (cash, debt, stock), the "
           "interest rates, the buyer's share price, fees, synergies and the purchase price allocation. Second, "
           "project both companies' income statements on their own. Third, combine them and adjust: add the "
           "synergies, subtract interest on new debt and interest lost on cash used, add the new depreciation and "
           "amortisation from the write-ups, and spread the financing fees. Fourth, divide pro forma net income by "
           "the pro forma share count, the buyer's shares plus any issued in the deal. Compare that EPS with the "
           "buyer's standalone EPS each year, and build the combined balance sheet with goodwill to check credit "
           "metrics.",
         fu="What do you show at the end? Accretion or dilution by year, the synergies needed to break even (see "
            "4.15) and sensitivity tables, for example price against the share of stock in the funding."),
    dict(id="4.58", lvl="ADVANCED", part=H,
         q="Run a two-year accretion test. Buyer: net income $200 in year one and $220 in year two, 100 shares at "
           "$40. Target: net income $30 and $33. Price $600, half in new stock at $40, half in new debt at 6%. "
           "Pre-tax synergies of $10 in year one and $20 in year two, and $8 a year of new depreciation and "
           "amortisation from the write-ups.",
         a="The stock half, $300 at $40, means 7.5 new shares, so 107.5 in total. The debt half costs $300 × 6% = "
           "$18 of interest a year. Year one: the pre-tax adjustments are +$10 − $8 − $18 = −$16, or −$12 after "
           "tax, so pro forma net income is $200 + $30 − $12 = $218 and EPS is $218 / 107.5 = about $2.03, against "
           "$2.00 standalone: accretive by about 1.4%. Year two: +$20 − $8 − $18 = −$6, or −$4.50 after tax, so net "
           "income is $220 + $33 − $4.50 = $248.50 and EPS is about $2.31 against $2.20: accretive by about 5.1%.",
         fu="What did we leave out? Debt repayment, which lowers interest in year two, fees, and any interest the "
            "target's own debt cost if it is refinanced. In a full model each of these is a line."),
    dict(id="4.59", lvl="INTERMEDIATE", part=H,
         q="The buyer funds part of a deal with $200 of its own cash, which earns 3% interest. How does that enter "
           "the merger model, and what other adjustments are easy to forget?",
         a="The cash stops earning interest, so pro forma net income loses $200 × 3% = $6 before tax, $4.50 after "
           "tax. Cash is not free: its cost is the interest it no longer earns, which is why cash is usually the "
           "cheapest way to pay (see 4.12). Other adjustments that are easy to forget: interest saved if the target's "
           "debt is repaid, amortisation of the new financing fees (see 4.39), removing the target's old "
           "amortisation of intangibles written off in the deal and replacing it with the new amortisation, and the "
           "target's minority interests or preferred dividends if any remain.",
         trap="Adding the target's whole net income without asking whether its old interest expense stays. If its "
              "debt is refinanced, the old interest disappears and the new interest takes its place."),
    dict(id="4.60", lvl="ADVANCED", part=H,
         q="Which EPS should the accretion test use: reported EPS or adjusted (cash) EPS?",
         a="Both are usually shown, and many buyers lead with adjusted EPS. Reported EPS includes the new "
           "amortisation of acquired intangibles and one-off charges such as deal fees and the inventory step-up "
           "(see 4.40), which can make a sound deal look dilutive. Adjusted EPS adds back the amortisation of "
           "acquired intangibles and the one-off items, on the argument that they are non-cash or will not recur. "
           "The honest answer gives both, says which adjustments were made, and checks that the deal still works "
           "on cash flow per share, because adjusted measures can be stretched.",
         fu="Which adjustment is most debated? Adding back stock-based compensation. It is a real cost to "
            "shareholders, paid in shares instead of cash. See 2.35 and 3.30."),
    dict(id="4.61", lvl="ADVANCED", part=H,
         q="Two companies plan a merger of equals. A has 100 shares at $45 and net income of $300. B has 80 shares "
           "at $30 and net income of $200. B's shareholders ask for 40% of the combined company. What exchange "
           "ratio and premium does that imply?",
         a="Start with contribution analysis: B contributes $200 of the $500 of net income, 40%, but only $2,400 of "
           "the $6,900 of combined market value, about 34.8%. For B's holders to own 40%, the new shares x must "
           "satisfy x / (100 + x) = 40%, so x = about 66.67 shares for B's 80 shares: an exchange ratio of about "
           "0.8333 A shares per B share. At A's $45 price, that is $37.50 per B share, a 25% premium to B's $30. "
           "So A's holders would be paying a premium in a deal called a merger of equals, which is why the "
           "negotiation is about which contribution measure is fair.",
         fu="Which measures do the two sides argue for? Each side argues for the measure on which it contributes "
            "most: here B points to earnings and A to market value. Revenue, EBITDA, cash flow and forecasts are "
            "also used."),
    dict(id="4.62", lvl="ADVANCED", part=H,
         q="In the 4.58 deal, what is the most the buyer can pay entirely in stock without diluting year-one EPS, "
           "first ignoring synergies and write-ups, then including them?",
         a="Without adjustments, an all-stock deal breaks even when the price-to-earnings multiple paid equals the "
           "buyer's own: the buyer trades at $40 / $2.00 = 20x, so it can pay 20 × $30 = $600. Check: $600 / $40 = "
           "15 new shares and ($200 + $30) / 115 = $2.00. With the year-one synergies of $10 and the $8 of new "
           "depreciation and amortisation, net income gains $2 × 75% = $1.50 to $231.50, so the share count can rise "
           "to $231.50 / $2.00 = 115.75: 15.75 new shares, or a price of $630.",
         fu="Why test a maximum price at all? Because it frames the negotiation: the buyer knows how far it can go "
            "before the deal dilutes earnings, and can then decide whether synergies justify going further. See "
            "4.19."),

    # ---------------- Part I: carve-outs, spin-offs and stakes ----------------
    dict(id="4.63", lvl="BASIC", part=I,
         q="A company wants to separate a division. What are its options?",
         a="Three main ones. A sale to a strategic or financial buyer brings in cash and a clean exit, but the gain "
           "may be taxed. A spin-off hands the division's shares to the parent's own shareholders: no cash comes in, "
           "but it can be tax-free and lets the market value the division on its own. A carve-out IPO sells part of "
           "the division to the public, raising cash while the parent keeps control, often as a step before a full "
           "spin-off. The right choice depends on whether the parent needs cash, the tax cost and whether a buyer "
           "would pay more than the market.",
         note="In the US a spin-off can be tax-free if it meets the conditions of Section 355; in the UK demergers "
              "have their own reliefs and conditions. Both are settled with tax advisers before announcement."),
    dict(id="4.64", lvl="INTERMEDIATE", part=I,
         q="A parent sells a division with $50 of EBITDA after $15 of allocated head-office costs. $6 of those costs "
           "will stay with the parent after the sale. Running the services on its own will cost the division $18. "
           "What EBITDA should a buyer value, at 8.0x, and what happens to the parent?",
         a="The buyer should value the division's standalone EBITDA: add back the $15 allocation and subtract the "
           "$18 it will really cost, $50 + $15 − $18 = $47. At 8.0x that is $376, not the $400 the reported figure "
           "suggests. The parent loses the $15 allocation but only $9 of the costs leave with the division, so $6 "
           "of stranded costs stay behind and lower its own EBITDA until it cuts them. Until the division builds "
           "its own systems, the parent often provides services under a transition services agreement (TSA), for "
           "a fee, for an agreed period after closing.",
         trap="Valuing a carve-out on the allocated costs. Allocations are an accounting split, not the cost of "
              "standing alone, which is often higher."),
    dict(id="4.65", lvl="INTERMEDIATE", part=I,
         q="Why might a buyer take a minority stake or form a joint venture instead of buying a whole company? A "
           "buyer pays $300 for 30% of a company that earns $50.",
         a="A stake costs less, keeps the seller involved and lets the buyer learn the business before committing, "
           "with an option to buy more later. A joint venture shares the cost and risk of a new project between two "
           "partners. The price is control: the buyer cannot direct the strategy or take the cash flows. The "
           "accounting follows: with significant influence or joint control the buyer uses the equity method, "
           "booking 30% × $50 = $15 of income, so it paid $300 / $15 = 20x its share of earnings. Nothing is "
           "consolidated, so in valuation the stake is added in the bridge, as in 2.12.",
         fu="Why might a minority stake come with a lower price per share than a takeover? There is no control "
            "premium, and the buyer may also ask for protections instead: board seats, vetoes on key decisions or "
            "an option to buy the rest. See 1.64."),
    dict(id="4.66", lvl="ADVANCED", part=I,
         q="A group has division A with $200 of EBITDA, whose peers trade at 8.0x, and division B with $100 of "
           "EBITDA, whose peers trade at 12.0x. The group trades at 8.5x its $300 of EBITDA. B would need $10 of "
           "extra costs a year to stand alone. Should it spin B off?",
         a="On a sum-of-the-parts basis (see 3.7), A is worth $1,600 and B $1,200: $2,800 in total, against the "
           "group's market value of $2,550. The conglomerate discount is $250, about 8.9%. Separating B costs $10 "
           "of EBITDA, worth $120 at B's 12.0x. If both parts then trade in line with their peers, the spin-off "
           "creates about $250 − $120 = $130 of value. The case rests on that assumption, and on one-off "
           "separation costs and the tax cost of the split.",
         fu="Why might the discount not close? If investors see the group as the right owner of B, or B is too "
            "small to attract coverage on its own, the parts may not trade at their peers' multiples."),

    # ---------------- Part J: private equity buyers and strategics ----------------
    dict(id="4.67", lvl="ADVANCED", part=J,
         q="How does a private equity buyer work out the most it can pay? A target has $100 of EBITDA, expected to "
           "reach $140 in five years. The sponsor can borrow $500, expects $250 of it to be repaid by year five, "
           "assumes a 9.0x exit and needs a 20% IRR.",
         a="It works backwards from the exit. Exit value is $140 × 9.0x = $1,260; less $250 of remaining debt, the "
           "equity is worth $1,010. A 20% IRR over five years means a 1.2^5 = about 2.49x return, so the most the "
           "sponsor can put in is $1,010 / 1.2^5 = about $405.90 of equity. Add the $500 of debt and it can pay about "
           "$905.90, roughly 9.1x EBITDA. A strategic buyer starts instead from what the target is worth to it, "
           "standalone value plus the synergies it expects, and with synergies it can often pay more. See 3.26.",
         fu="How can a sponsor win anyway? More debt, a higher growth plan, a lower return target, a faster exit "
            "or synergies of its own, if the target joins a company the fund already owns. See 4.68."),
    dict(id="4.68", lvl="INTERMEDIATE", part=J,
         q="A sponsor buys a platform company with $100 of EBITDA at 10.0x and then buys smaller competitors with $50 "
           "of EBITDA in total at 6.0x. If the combined company exits at 10.0x, how much value does the strategy "
           "create?",
         a="The sponsor spends $1,000 + $300 = $1,300. The combined $150 of EBITDA at 10.0x is worth $1,500, so it "
           "creates $200 of value before any growth or synergies. This is buy-and-build: small companies sell at "
           "lower multiples than large ones, and once inside a bigger, better-run platform their earnings are "
           "valued at the platform's multiple. Cost savings from combining them add to the gain.",
         trap="Treating the multiple gap as guaranteed. It depends on the exit multiple holding, and integration "
              "of many small deals is often harder than the model assumes."),
    dict(id="4.69", lvl="BASIC", part=J,
         q="Tell me about a deal you have followed recently. How should you structure the answer?",
         a="Pick a deal you can discuss for five minutes, not the biggest headline. Cover, in order: who bought "
           "whom and why (the strategic rationale in one sentence), the price and how it was paid for, the "
           "multiple and premium paid and how they compare with peers, the expected synergies, the market's "
           "reaction, and your own view with one risk. Use only figures you have read in the announcement or the "
           "press; if you do not remember a number, say so instead of guessing. End with what you would watch "
           "next, such as regulatory approval or integration.",
         fu="What if the interviewer disagrees with your view? Defend it with the reasoning, acknowledge the "
            "strongest counterpoint and show you can change your mind on evidence. They are testing judgement, "
            "not the conclusion."),
]
