"""YouTube #17 (30 Nov 2026), what if: $1 billion. Every figure on screen and in the narration, recomputed."""
B = 1_000_000_000
yr = 365.25 * 24 * 3600
print("billion seconds, years:", round(B / yr, 2))                     # 31.69
print("million seconds, days:", round(1e6 / 86400, 2))                 # 11.57
med = 87_460                                                            # Census, P60-289, 2025 median household income
print("years of median income:", round(B / med))                        # 11,434
roma = 247_308                                                          # Motor1: Roma's starting price when it left production in 2024
n = B // roma
print("Romas:", n, "left over $", B - n * roma)                         # 4,043
ship = 13_752                                                           # Ferrari, 2024 shipments
print("share of 2024 shipments:", round(n / ship * 100, 1), "%")        # 29.4
cmd = 6.05e9                                                            # Commanders, NFL-record price in media reports
print("share of the Commanders price:", round(B / cmd * 100, 1), "%, 1 in", round(cmd / B, 2))   # 16.5%, 6.05
stk = 1.05e9                                                            # Stockton FY2026-27 citywide expenditures, about
print("months of Stockton:", round(B / stk * 12, 2), "days:", round(B / stk * 365))   # 11.43 months, 348 days
pol, fire = 202.2e6, 101.6e6
print("police+fire $M:", (pol + fire) / 1e6, "everything else about $M:", round((stk - pol - fire) / 1e6, 1))
for r in (.03, .04, .05):
    print(f"{r:.0%}: ${B * r / 1e6:.0f}M a year, ${B * r / 365:,.0f} a day")
print("4% covers $100,000 a day:", B * .04 / 365 >= 100_000)
print("trillion seconds, years:", round(1e12 / yr))                    # 31,688
print("40-year career at the median, $:", med * 40, "careers in a billion:", round(B / (med * 40), 1))   # 3,498,400; 285.8
print("Roma at $1 a second, days:", round(roma / 86400, 2))            # 2.86
print("4,043 cars in months of 2024 shipments:", round(n / ship * 12, 2))   # 3.53
print("4% over 31.69 years, $bn:", round(B * .04 * B / yr / 1e9, 4))    # 1.2676
print("Stockton general fund, police and fire share:", 344.5, "77%")    # as reported (Stocktonia)
import datetime
print("Stockton budget gone on:", datetime.date(2026, 7, 1) + datetime.timedelta(days=round(B / stk * 365)))   # 2027-06-14
