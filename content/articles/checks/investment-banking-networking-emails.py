"""Checks every number in content/articles/investment-banking-networking-emails.md. Run from the repo root."""
import datetime as dt
import os
import re

PATH = "content/articles/investment-banking-networking-emails.md"
text = open(PATH, encoding="utf-8").read()
body = text.split("---", 2)[2]
count = lambda s: len(re.findall(r"[A-Za-z0-9']+", s))

# Blockquotes in order: 1 the good email, 2 the weak email, 3 the follow-up, 4 the thank-you
quotes, cur = [], []
for line in body.splitlines():
    if line.startswith(">"):
        cur.append(line[1:].strip())
    elif cur:
        quotes.append(cur)
        cur = []
assert len(quotes) == 4, len(quotes)


def paragraphs(lines):
    paras, p = [], []
    for ln in lines:
        if ln:
            p.append(ln)
        elif p:
            paras.append(p)
            p = []
    if p:
        paras.append(p)
    return paras


# Worked example 1: part counts (subject and greeting not counted)
good = paragraphs(quotes[0])
assert good[0][0].startswith("Subject: ") and good[1] == ["Hi Ms. Reyes,"]
parts = {
    "Who and how found": count(" ".join(good[2])),
    "Why this person": count(" ".join(good[3])),
    "The ask": count(" ".join(good[4])),
    "Sign-off": count(" ".join(good[5])),
}
budget = {"Who and how found": 25, "Why this person": 40, "The ask": 30, "Sign-off": 15}
total = sum(parts.values())
assert sum(budget.values()) == 110
for k in parts:
    assert parts[k] <= budget[k], (k, parts[k])
    assert f"| {k} | {budget[k]} | {parts[k]} |" in body, (k, parts[k])
assert f"| Total | 110 | {total} |" in body, total
assert f"At {total} words" in body
assert total < 120  # the short answer's limit
assert "20 minutes" in good[4][0]
subject_good = good[0][0][len("Subject: "):]

# Worked example 2: the weak email
weak = paragraphs(quotes[1])
assert weak[0] == ["Dear Sir/Madam,"]
weak_words = count(" ".join(" ".join(p) for p in weak[1:]))
assert weak_words > 120
assert f"The weak email runs {weak_words} words" in body, weak_words
diff = weak_words - total
assert f"The rewrite is {diff} words shorter" in body, diff
# Scorecard: five yes/no tests, weak 0 and rewrite 5
card = body.split("Score both against five yes-or-no tests:")[1].split("| Score |")[0]
rows = [r for r in card.splitlines() if r.startswith("| ") and not r.startswith("| Test") and "---" not in r]
assert len(rows) == 5
assert sum(r.split("|")[2].strip() == "Yes" for r in rows) == 0
assert sum(r.split("|")[3].strip() == "Yes" for r in rows) == 5
assert "| Score | 0 of 5 | 5 of 5 |" in body

# Subject lines: lengths in the table, all under 60, the first is the one in the email
subs = re.findall(r"^\| (.+?) \| (\d+) \|$", body.split("## Subject lines")[1].split("## ")[0], re.M)
assert len(subs) == 3
for s, n in subs:
    assert len(s) == int(n) and len(s) < 60, (s, len(s))
assert subs[0][0] == subject_good

# Follow-up and thank-you word counts
fu = count(" ".join(" ".join(p) for p in paragraphs(quotes[2])))
ty = count(" ".join(" ".join(p) for p in paragraphs(quotes[3])))
assert f"Here's Maya's follow-up, {fu} words" in body, fu
assert f"Here's Maya's, {ty} words" in body, ty
assert "15 minutes" in " ".join(quotes[2])

# Worked example 3: the timeline
d0 = dt.date(2027, 2, 2)
day = lambda d: d.strftime("%A")
assert day(d0) == "Tuesday"
follow = d0 + dt.timedelta(7)
move_on = follow + dt.timedelta(7)
reply = dt.date(2027, 2, 10)
call = dt.date(2027, 2, 18)
update = dt.date(2027, 5, 18)
for d, label in [(d0, "2 February"), (follow, "9 February"), (move_on, "16 February"), (reply, "10 February"),
                 (call, "18 February"), (update, "18 May")]:
    assert f"{day(d)} {label}" in body, (d, label)
assert reply == follow + dt.timedelta(1)
between = [reply + dt.timedelta(i) for i in range(1, (call - reply).days) if (reply + dt.timedelta(i)).weekday() < 5]
assert [d.day for d in between] == [11, 12, 15, 16, 17]
assert "five working days" in body and "11, 12, 15, 16 and 17 February" in body
months = (update.year - call.year) * 12 + update.month - call.month
assert months == 3 and update.day == call.day

# Worked example 4: tracker dates and weekly time budget
tracker = re.findall(r"^\| Contact (\d) \| [^|]+ \| (\w{3} \d+ Feb) \| (\w{3} \d+ Feb) \| (\w{3} \d+ Feb) \|", body, re.M)
assert len(tracker) == 4
parse = lambda s: dt.datetime.strptime(s + " 2027", "%a %d %b %Y").date()
for _, sent, fu_d, mo in tracker:
    s, f, m = parse(sent), parse(fu_d), parse(mo)
    for d, lab in [(s, sent), (f, fu_d), (m, mo)]:
        assert d.strftime("%a") == lab[:3], lab
    assert f - s == dt.timedelta(7) and m - f == dt.timedelta(7)
per_email = 15 + 10
assert per_email == 25
emails = 8
mins = emails * per_email
assert mins == 200 and divmod(mins, 60) == (3, 20)
assert mins + 8 * 5 == 240 == 4 * 60
assert "that's 25 minutes per email" in body
assert "200 minutes, or 3 hours 20 minutes" in body and "you're at\n4 hours a week" in body

# Sourced numbers stated as the sources give them
for s in ["20 to 30 minutes", "20-minute chat", "5 to 7 days", "within 24 hours", "15 minutes",
          "two or three other names", "four or five"]:
    assert s in body, s

# Every /questions/ link points at an existing question page; guide links are known pages
for slug in re.findall(r"\(/questions/([a-z0-9-]+)/\)", text):
    assert os.path.exists(f"content/questions/{slug}.json"), slug
guides = re.findall(r"\(/guides/([a-z0-9-]+)/\)", text)
assert guides and all(g in {"dcf", "three-statements", "why-ib"} for g in guides)
assert "why-ib" in guides
n_links = len(set(re.findall(r"\(/questions/([a-z0-9-]+)/\)", text)))

# Article shape: front matter limits, word count, no em/en dashes, FAQ count
fm = text.split("---")[1]
title = re.search(r'^title: "(.*)"$', fm, re.M).group(1)
desc = re.search(r'^description: "(.*)"$', fm, re.M).group(1)
assert len(title) < 60, len(title)
assert len(desc) < 155, len(desc)
assert re.search(r"^guide: why$", fm, re.M)
n_words = len(re.findall(r"[A-Za-z0-9$%']+", re.sub(r"\(http[^)]*\)|\(/[^)]*\)", "", body)))
assert 1200 <= n_words <= 2000, n_words
assert "—" not in text and "–" not in text
faq = body.split("## FAQs")[1].split("## ")[0]
n_faq = len(re.findall(r"^\*\*.*\?\*\*$", faq, re.M))
assert 3 <= n_faq <= 5, n_faq
print(f"investment-banking-networking-emails: OK ({n_words} words, email {total}, weak {weak_words}, "
      f"follow-up {fu}, thank-you {ty}, {n_links} question links, {n_faq} FAQs, title {len(title)}, "
      f"description {len(desc)})")
