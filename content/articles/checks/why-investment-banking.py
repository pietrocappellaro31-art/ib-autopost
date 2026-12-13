"""Checks every number in content/articles/why-investment-banking.md. Run from the repo root."""
import os
import re

close = lambda a, b: abs(a - b) < 1e-9
text = open("content/articles/why-investment-banking.md", encoding="utf-8").read()

# Pace: 150 words a minute is 2.5 words a second
wpm = 150
wps = wpm / 60
assert close(wps, 2.5)

# One-minute budget table
budget = {"Origin": 16, "Fit": 24, "Proof and close": 20}
assert sum(budget.values()) == 60
words = {k: s * wps for k, s in budget.items()}
assert words == {"Origin": 40, "Fit": 60, "Proof and close": 50}
assert sum(words.values()) == 150
for part, secs in budget.items():
    assert f"| {part} | {secs} | {int(words[part])} |" in text, part
assert "| Total | 60 | 150 |" in text

# Ranges quoted from the sources: 60 to 90 s; 90 s ceiling is 225 words
assert close(90 * wps, 225)



# Trimming: 270 words in 1:48
draft_words, draft_secs = 270, 1 * 60 + 48
assert draft_secs == 108
assert close(draft_words / draft_secs * 60, 150)
target_words = 75 * wps
assert close(target_words, 187.5) and round(target_words + 0.5) == 188
cut = draft_words - 188
assert cut == 82
assert 0.30 <= cut / draft_words < 0.31  # "about 30%"

# The two answers: weak about 75 words, rewrite about 150 (about a minute)
quotes, cur = [], []
for line in text.splitlines():
    if line.startswith(">"):
        cur.append(line[1:].strip())
    elif cur:
        quotes.append(" ".join(cur))
        cur = []
assert len(quotes) == 2, len(quotes)
count = lambda s: len(re.findall(r"[A-Za-z0-9']+", s))
weak, strong = count(quotes[0]), count(quotes[1])
assert 70 <= weak <= 80, weak  # "about 75 words"
assert 140 <= strong <= 160, strong
assert 0.9 <= strong / wpm <= 1.1, strong / wpm
assert "six listed device makers" in quotes[1] and "three healthcare bankers" in quotes[1]

# Scorecard: four tests, 0 to 2 each, max 8; weak 1, rewrite 7
tests = ["Ability", "Judgment", "Commitment", "Fit"]
assert len(tests) * 2 == 8
weak_score = {"Ability": 0, "Judgment": 1, "Commitment": 0, "Fit": 0}
strong_score = {"Ability": 2, "Judgment": 2, "Commitment": 1, "Fit": 2}
assert sum(weak_score.values()) == 1 and sum(strong_score.values()) == 7
assert "scores 1 of 8" in text and "The rewrite scores 7" in text
assert 7 >= 6  # rewrite clears the "6 or more" bar

# Worksheet budgets add to the one-minute total
ws = [40, 60, 40, 10]
assert sum(ws) == 150
for box, b in zip(["1. Origin", "2. Fit", "3. Proof", "4. Close"], ws):
    assert re.search(rf"\| {re.escape(box)} \|[^\n]*\| {b} \|", text), box
# Proof (40) + close (10) equals the budget's proof-and-close 50
assert ws[2] + ws[3] == words["Proof and close"]
# Words a minute formula on the trimming example
assert close(270 * 60 / 108, 150)

# Six follow-ups answered
follow = text.split("## The follow-ups that come next")[1].split("## ")[0]
assert len(re.findall(r"^\*\*.*\?\*\*", follow, re.M)) == 6

# Every /questions/ link points at an existing question page; guide links are known pages
for slug in re.findall(r"\(/questions/([a-z0-9-]+)/\)", text):
    assert os.path.exists(f"content/questions/{slug}.json"), slug
guides = re.findall(r"\(/guides/([a-z0-9-]+)/\)", text)
for gd in guides:
    assert gd in {"dcf", "three-statements", "why-ib"}, gd
assert "why-ib" in guides

# Article shape: front matter limits, word count, no em/en dashes, FAQ count
fm = text.split("---")[1]
title = re.search(r"^title: '(.*)'$", fm, re.M).group(1)
desc = re.search(r'^description: "(.*)"$', fm, re.M).group(1)
assert len(title) < 60, len(title)
assert len(desc) < 155, len(desc)
assert re.search(r"^guide: why$", fm, re.M)
body = text.split("---", 2)[2]
n_words = len(re.findall(r"[A-Za-z0-9$%']+", re.sub(r"\(http[^)]*\)|\(/[^)]*\)", "", body)))
assert 1200 <= n_words <= 2000, n_words
assert "—" not in text and "–" not in text
faq = body.split("## FAQs")[1].split("## ")[0]
n_faq = len(re.findall(r"^\*\*.*\?\*\*$", faq, re.M))
assert 3 <= n_faq <= 5, n_faq
print(f"why-investment-banking: OK ({n_words} words, answers {weak} and {strong} words, {n_faq} FAQs, "
      f"title {len(title)}, description {len(desc)})")
