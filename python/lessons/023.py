prices = {"りんご": 120, "みかん": 80, "ぶどう": 150}

# 1. 値段に応じて、辞書に入れる値を選ぶ
print("1. 値段で表示を選ぶ")
labels = {
    name: ("100円以上" if price >= 100 else "100円未満")
    for name, price in prices.items()
}
print(labels)

# 2. 在庫があるかどうかで、表示を選ぶ
print("2. 在庫数で表示を選ぶ")
stock = {"りんご": 3, "みかん": 0, "ぶどう": 2}
status = {
    name: ("在庫あり" if count > 0 else "売り切れ")
    for name, count in stock.items()
}
print(status)
