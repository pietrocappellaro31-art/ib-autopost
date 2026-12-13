from _bs import close
rev, cost = 100, 60
accrual = {"dec": rev - cost, "jan": 0}
cash = {"dec": -cost, "jan": rev}
assert close(accrual["dec"], 40) and close(cash["dec"], -60) and close(cash["jan"], 100)
assert close(sum(accrual.values()), sum(cash.values())) and close(sum(cash.values()), 40)
print("cash-vs-accrual-accounting: OK")
