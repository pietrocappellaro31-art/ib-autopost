from _bs import close, TAX
ev, ebitda = 1000, 100
assert close(ev / ebitda, 10.0)
for da, ebit_x, ni_x, pe_x, evebit_x in [(10, 90, 67.5, 14.8, 11.1), (40, 60, 45, 22.2, 16.7)]:
    ebit = ebitda - da
    ni = ebit * (1 - TAX)  # no debt, so no interest
    assert close(ebit, ebit_x) and close(ni, ni_x)
    assert round(ev / ni, 1) == pe_x and round(ev / ebit, 1) == evebit_x
print("pe vs ev/ebitda: OK")
