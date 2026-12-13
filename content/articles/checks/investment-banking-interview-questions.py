"""Checks every number in content/articles/investment-banking-interview-questions.md. Run from the repo root."""
import os
import re

close = lambda a, b: abs(a - b) < 1e-9

# Chained technical: treasury stock method -> equity value -> EV -> multiples ($m, m shares)
basic, price = 100, 50
options, strike = 10, 20
assert strike < price  # in the money
proceeds = options * strike
assert proceeds == 200
bought_back = proceeds / price
assert close(bought_back, 4)
net_new = options - bought_back
assert close(net_new, 6)
diluted = basic + net_new
assert close(diluted, 106)
equity_value = diluted * price
assert close(equity_value, 5300)
debt, cash, ebitda = 1000, 300, 500
ev = equity_value + debt - cash
assert close(ev, 6000)
assert close(ev / ebitda, 12.0)
net_income = 265
eps = net_income / diluted
assert close(eps, 2.50)
assert close(price / eps, 20.0)

# Four-week spaced plan: 28 days, 60 questions (40 technical + 20 other)
days, n_q = 28, 60
assert 40 + 20 == n_q
assert close(days * 0.10, 2.8) and close(days * 0.20, 5.6)
assert 3 >= 2.8 and 5 <= 5.6  # 3 to 5 days sits inside the 10 to 20% band (rounded to whole days)


def passes(gap):
    return len(range(1, days + 1, gap))


assert passes(3) == 10 and passes(4) == 7 and passes(5) == 6
assert n_q / 3 == 20 and n_q / 4 == 15 and n_q / 5 == 12
assert n_q / 4 * 2 == 30  # minutes a day at two minutes a question

# Every /questions/ link points at an existing question page
text = open("content/articles/investment-banking-interview-questions.md", encoding="utf-8").read()
for slug in re.findall(r"\(/questions/([a-z0-9-]+)/\)", text):
    assert os.path.exists(f"content/questions/{slug}.json"), slug
for g in re.findall(r"\(/guides/([a-z0-9-]+)/\)", text):
    assert g in {"dcf", "three-statements", "why-ib"}, g

# Article shape: front matter limits, word count, no em/en dashes, FAQ count
fm = text.split("---")[1]
title = re.search(r'title: "(.*)"', fm).group(1)
desc = re.search(r'description: "(.*)"', fm).group(1)
assert len(title) < 60, len(title)
assert len(desc) < 155, len(desc)
body = text.split("---", 2)[2]
words = len(re.findall(r"[A-Za-z0-9$%']+", re.sub(r"\(http[^)]*\)|\(/[^)]*\)", "", body)))
assert 1200 <= words <= 2000, words
assert "—" not in text and "–" not in text
faq = body.split("## FAQs")[1].split("## ")[0]
n_faq = len(re.findall(r"^\*\*.*\?\*\*$", faq, re.M))
assert 3 <= n_faq <= 5, n_faq
print(f"investment-banking-interview-questions: OK ({words} words, {n_faq} FAQs, title {len(title)}, description {len(desc)})")
