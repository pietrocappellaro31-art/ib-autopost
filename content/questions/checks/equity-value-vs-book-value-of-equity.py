from _bs import close
mcap = 100 * 20
book = 500
assert close(mcap, 2000) and close(mcap / book, 4.0)
print("equity-value-vs-book-value-of-equity: OK")
