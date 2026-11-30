prices = {"ノート": 120, "えんぴつ": 80, "消しゴム": 100}

# 商品名をキーにして、2個分の代金を値にする
print("1. 2個分の代金")
two_item_prices = {name: price * 2 for name, price in prices.items()}
print(two_item_prices)

# 1個の値段が100円以上の商品だけを集める
print("2. 100円以上の商品")
selected_prices = {name: price for name, price in prices.items() if price >= 100}
print(selected_prices)
