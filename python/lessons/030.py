# 商品のデータ
products = [
    {"name": "りんご", "price": 120},
    {"name": "みかん", "price": 80},
    {"name": "バナナ", "price": 150},
    {"name": "ぶどう", "price": 300}
]

# 値段の合計を求める関数
def total_price(items):
    total = 0
    for item in items:
        total += item["price"]
    return total

# 1. 商品の一覧を表示する
print("1. 商品の一覧")
for i, product in enumerate(products, start=1):
    name = product["name"]
    price = product["price"]
    print(f"{i}. {name}：{price}円")

# 2. 100円以上の商品を集める
print("\n2. 100円以上の商品")
selected = [p for p in products if p["price"] >= 100]

names = [p["name"] for p in selected]
print("、".join(names))

# 3. 値段の合計を表示する
print("\n3. 値段の合計")
print(f"全商品：{total_price(products)}円")
print(f"100円以上の商品：{total_price(selected)}円")
