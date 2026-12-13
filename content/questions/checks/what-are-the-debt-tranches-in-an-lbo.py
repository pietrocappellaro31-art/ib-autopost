from _lbo import *
tlb, notes = 150, 100
assert close(tlb + notes, DEBT0) and close(DEBT0 / EBITDA0, 5.0) and close(tlb / EBITDA0, 3.0)
i = tlb * 0.07 + notes * 0.095
assert close(tlb * 0.07, 10.5) and close(notes * 0.095, 9.5) and close(i, 20) and close(i / DEBT0, RATE)
assert close(EBITDA0 / i, 2.5)
print("what-are-the-debt-tranches-in-an-lbo: OK")
