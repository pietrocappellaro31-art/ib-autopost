"""Calculation checks for YouTube #18 (1 Dec 2026), John Law and the Mississippi Bubble. Every figure the film derives
from its sources, recomputed. Sources: [VEL] Velde, Chicago Fed WP 2003-31; [MDA] Mississippi History Now (Moen,
2001); [BRI] Britannica; [HNO] Historic New Orleans Collection. Run: python3 build/plans/ep018_checks.py"""
import datetime as D

ok = []
def check(name, got, want, tol=1e-9):
    assert abs(got - want) <= tol, (name, got, want)
    ok.append(name)

check("rise 1718 about 250L to peak 10,000L (VEL p.44) = 40 times", 10000 / 250, 40)
check("rise from the 1717 issue price 500L (VEL p.17) = 20 times", 10000 / 500, 20)
months = (2020 - 2018)  # 'during the year 1718' to January 1720: at most about 24 months, so 'under two years'
check("1718 to Jan 1720 spans at most two calendar years", months, 2)
check("debt ordered repaid 31 Aug 1719 (VEL Table 3) about 1.5 billion", round(1_499_839_275 / 1e9, 1), 1.5)
check("debt 2,800mL at Louis XIV's death = output 2,800mL (VEL p.7, fn 4): about one year", 2800 / 2800, 1.0)
check("decree 21 May rescinded 27 May (VEL p.30): six days", (D.date(1720, 5, 27) - D.date(1720, 5, 21)).days, 6)
check("dismissed 28 May = the day after the reversal (VEL p.31)", (D.date(1720, 5, 28) - D.date(1720, 5, 27)).days, 1)
check("recalled 1 June: within days of 28 May", (D.date(1720, 6, 1) - D.date(1720, 5, 28)).days, 4)
check("peak 10,000 (Jan 1720) to about 1,000 (Dec 1720, MDA): a fall of 90%", 1 - 1000 / 10000, .90)
check("support value 4.96bnL vs output 2.8bnL (VEL fn 32, fn 4): about 1.8 times", round(4.96 / 2.8, 2), 1.77)
check("share fixed at 9,000 (5 Mar 1720) to 5,000 under the decree: cut by 4,000", 9000 - 5000, 4000)
check("issue prices 1719 (VEL p.17): 550, 1,000, 5,000; each above the 500 issue", min(550, 1000, 5000) > 500, True)
check("26 Aug 1719 3,600L to 9 Sep 1719 5,350L (VEL p.20): +48.6% in two weeks", round(5350 / 3600 - 1, 3), .486)
print(f"{len(ok)} checks passed")
for n in ok:
    print(" -", n)
