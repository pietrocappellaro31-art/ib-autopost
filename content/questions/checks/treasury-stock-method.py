from _bs import close
price, basic = 20, 100
opts_a, k_a = 10, 10   # in the money
opts_b, k_b = 5, 25    # out of the money
rsus = 2
assert k_a < price and k_b > price
proceeds = opts_a * k_a
bought_back = proceeds / price
net_a = opts_a - bought_back
assert close(proceeds, 100) and close(bought_back, 5) and close(net_a, 5)
assert close(opts_a * (price - k_a) / price, net_a)  # shortcut
diluted = basic + net_a + rsus
assert close(diluted, 107)
assert close(diluted * price, 2140) and close(basic * price, 2000)
print("treasury-stock-method: OK")
