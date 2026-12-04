"""YouTube #21 (4 Dec 2026), what if: $10 a day for 30 years. Every figure, recomputed.
[DAM] Damodaran, NYU Stern, histretSP.html (updated 5 Jan 2026) for 2019-2025 and 1990-2018 (checked equal);
      histretSPX.html (updated 5 Jan 2019) for 1928-2018. S&P 500 including dividends, nominal, a year.
[CPI] Minneapolis Fed, CPI 1913-: annual average CPI-U (1982-84 = 100).
[FDIC] FRED SNDR, National Rate: Savings, Nov 2026 = 0.39% (FDIC)."""
SP = [43.81,-8.30,-25.12,-43.84,-8.64,49.98,-1.19,46.74,31.94,-35.34,29.28,-1.10,-10.67,-12.77,19.17,25.06,19.03,35.82,-8.43,5.20,
      5.70,18.30,30.81,23.68,18.15,-1.21,52.56,32.60,7.44,-10.46,43.72,12.06,0.34,26.64,-8.81,22.61,16.42,12.40,-9.97,23.80,10.81,
      -8.24,3.56,14.22,18.76,-14.31,-25.90,37.00,23.83,-6.98,6.51,18.52,31.74,-4.70,20.42,22.34,6.15,31.24,18.49,5.81,16.54,31.48,
      -3.06,30.23,7.49,9.97,1.33,37.20,22.68,33.10,28.34,20.89,-9.03,-11.85,-21.97,28.36,10.74,4.83,15.61,5.48,-36.55,25.94,14.82,
      2.10,15.89,32.15,13.52,1.38,11.77,21.61,-4.23,31.21,18.02,28.47,-18.04,26.06,24.88,17.78]
YRS = list(range(1928, 2026)); assert len(SP) == len(YRS) == 98
R = dict(zip(YRS, [x / 100 for x in SP]))
CPI = {1927:17.4,1928:17.2,1929:17.2,1930:16.7,1931:15.2,1932:13.6,1933:12.9,1934:13.4,1935:13.7,1936:13.9,1937:14.4,1938:14.1,1939:13.9,
1940:14.0,1941:14.7,1942:16.3,1943:17.3,1944:17.6,1945:18.0,1946:19.5,1947:22.3,1948:24.0,1949:23.8,1950:24.1,1951:26.0,1952:26.6,1953:26.8,
1954:26.9,1955:26.8,1956:27.2,1957:28.1,1958:28.9,1959:29.2,1960:29.6,1961:29.9,1962:30.3,1963:30.6,1964:31.0,1965:31.5,1966:32.5,1967:33.4,
1968:34.8,1969:36.7,1970:38.8,1971:40.5,1972:41.8,1973:44.4,1974:49.3,1975:53.8,1976:56.9,1977:60.6,1978:65.2,1979:72.6,1980:82.4,1981:90.9,
1982:96.5,1983:99.6,1984:103.9,1985:107.6,1986:109.6,1987:113.6,1988:118.3,1989:124.0,1990:130.7,1991:136.2,1992:140.3,1993:144.5,1994:148.2,
1995:152.4,1996:156.9,1997:160.5,1998:163.0,1999:166.6,2000:172.2,2001:177.1,2002:179.9,2003:184.0,2004:188.9,2005:195.3,2006:201.6,2007:207.3,
2008:215.3,2009:214.5,2010:218.1,2011:224.9,2012:229.6,2013:233.0,2014:236.7,2015:237.0,2016:240.0,2017:245.1,2018:251.1,2019:255.7,2020:258.8,
2021:271.0,2022:292.7,2023:304.7,2024:313.7,2025:321.9}
Y = 365 * 10
print("a year:", Y, " 30 years paid in:", Y * 30); assert Y * 30 == 109_500
# 1. long run, 1928-2025
g = 1.0
for y in YRS: g *= 1 + R[y]
nom = g ** (1 / 98) - 1
real = (g / (CPI[2025] / CPI[1927])) ** (1 / 98) - 1
print(f"S&P 500 1928-2025 geometric: nominal {nom:.2%}, after inflation (annual-average CPI, approx) {real:.2%}")
print(f"prices 1995->2025: x{CPI[2025] / CPI[1995]:.2f}")
# 2. the assumption: end-of-year deposits, real
fv = lambda r, n=30, pmt=Y: pmt * ((1 + r) ** n - 1) / r if r else pmt * n
for r in (.0039, .04, .06, .07, .10):
    print(f"{r:.2%}: ${fv(r):,.0f}  growth ${fv(r) - 109500:,.0f} ({1 - 109500 / fv(r):.0%} of it)")
print(f"after 10/20 yrs at 7%: ${fv(.07, 10):,.0f} ${fv(.07, 20):,.0f}; last 10 years add ${fv(.07) - fv(.07, 20):,.0f} ({(fv(.07) - fv(.07, 20)) / fv(.07):.0%})")
print(f"start ten years late (20 years at 7%): ${fv(.07, 20):,.0f}, paid in ${Y * 20:,}")
print(f"1% fee (7% -> 6%): ${fv(.06):,.0f}, costs ${fv(.07) - fv(.06):,.0f}")
# savings at 0.39% nominal, and what it buys after 2.6% inflation? keep nominal
print(f"savings 0.39% nominal: ${fv(.0039):,.0f}")
# 3. what actually happened: $3,650 at the START of each year 1996..2025, nominal, value end 2025
def hist(y0, y1, start=True):
    b = 0.0
    for y in range(y0, y1 + 1):
        if start: b = (b + Y) * (1 + R[y])
        else: b = b * (1 + R[y]) + Y
    return b
h = hist(1996, 2025)
print(f"history 1996-2025, start of each year: ${h:,.0f} nominal; in 2025 prices same (nominal end)")
# value path 1996..2025 (end of year) for the chart
b, path = 0.0, []
for y in range(1996, 2026):
    b = (b + Y) * (1 + R[y]); path.append((y, round(b)))
print("path:", path)
print("2002 end vs paid:", path[6], Y * 7, " 2008 end vs paid:", path[12], Y * 13)
# every 30-year window since 1928 (start of year deposits), nominal
win = [(hist(s, s + 29), s) for s in range(1928, 2025 - 29 + 1)]
print(f"windows: {len(win)}; lowest ${min(win)[0]:,.0f} ({min(win)[1]}-{min(win)[1] + 29}); highest ${max(win)[0]:,.0f} ({max(win)[1]}-{max(win)[1] + 29})")
# real windows: deposits of $3,650 in today's prices each year, value deflated (annual average CPI): real return per year
def hist_real(y0):
    b = 0.0
    for y in range(y0, y0 + 30):
        rr = (1 + R[y]) / (CPI[y] / CPI[y - 1]) - 1
        b = (b + Y) * (1 + rr)
    return b
wr = [(hist_real(s), s) for s in range(1928, 1997)]
print(f"real windows: lowest ${min(wr)[0]:,.0f} ({min(wr)[1]}-{min(wr)[1] + 29}); highest ${max(wr)[0]:,.0f} ({max(wr)[1]}-{max(wr)[1] + 29}); 1996: ${hist_real(1996):,.0f}")
print(f"$20 a day for 20 years at 7%: ${fv(.07, 20, 7300):,.0f} vs $10 a day for 30: ${fv(.07):,.0f}")
print("real windows all above paid in:", all(v > 109500 for v, _ in wr), " nominal all above:", all(v > 109500 for v, _ in win))
print("days in 30 years (365):", 365 * 30)
print(f"$10 of 1995 in 2025: ${10 * CPI[1995] / CPI[2025]:.2f}")
print(f"fee share: {56219 / 344782:.1%} (1 in 6 = {1/6:.1%}); 2008: {R[2008]:.2%}; nominal avg {nom:.2%}")
