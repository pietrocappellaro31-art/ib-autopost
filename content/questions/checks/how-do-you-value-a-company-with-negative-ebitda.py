from _bs import close
rev = 200
assert close(rev * 3.0, 600) and close(rev * 4.0, 800)
fut = 40 * 12.0
assert close(fut, 480) and close(1.20 ** 3, 1.728)
assert round(fut / 1.20 ** 3) == 278
print("negative ebitda: OK")
