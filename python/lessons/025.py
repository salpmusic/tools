# 第25回：zip ～複数のリストを組にして取り出す～

names = ["りんご", "みかん", "バナナ"]
prices = [150, 100, 200]

# 1. 2つのリストを組にする
print("1. zipで組にする")

products = list(zip(names, prices))
print(products)

# 2. 組になった値を取り出す
print("\n2. 組になった値を取り出す")

for product in zip(names, prices):
    print(product)

# 3. それぞれの値を同時に取り出す
print("\n3. 商品名と価格を取り出す")

for name, price in zip(names, prices):
    print(f"{name}：{price}円")

# 4. 3つのリストを組にする
print("\n4. 3つのリストを組にする")

quantities = [2, 3, 1]

for name, price, quantity in zip(names, prices, quantities):
    print(f"{name}：{price}円 × {quantity}個")
    print(f"小計：{price * quantity}円")

# 5. 長さが異なるリストを組にする
print("\n5. 長さが異なる場合")

short_prices = [150, 100]

for name, price in zip(names, short_prices):
    print(f"{name}：{price}円")
