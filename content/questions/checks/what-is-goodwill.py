from _bs import TAX, close
price, book, writeup = 500, 300, 50
fv = book + writeup
gw = price - fv
assert close(fv, 350) and close(gw, 150)
dtl = writeup * TAX
fv_dtl = fv - dtl
gw_dtl = price - fv_dtl
assert close(dtl, 12.5) and close(fv_dtl, 337.5) and close(gw_dtl, 162.5)
print("what-is-goodwill: OK")
