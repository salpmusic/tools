# 1. 条件によって値を選ぶ・絞り込む
print("1. 値の選択と絞り込み")
numbers = [10, -3, 5, -2]
selected = [x if x >= 0 else 0 for x in numbers]
filtered = [x for x in numbers if x >= 0]
print(selected)
print(filtered)
print(numbers)

# 2. 文字列・タプル・辞書からリストを作る
print("2. さまざまなデータ")
name = "Tama"
print([c.upper() for c in name])
weights = (5, 10, 15)
print([w * 2 for w in weights])
prices = {"クッキー": 120, "ジャーキー": 200}
print([f"{name}: {price}円" for name, price in prices.items()])

# 3. 二重ループでひとまとめにする
print("3. 二重ループ")
groups = [[5, 10], [15, 20]]
items = []
for group in groups:
    for item in group:
        items.append(item)
print(items)
flat = [item for group in groups for item in group]
print(flat)

# 4. 辞書内包表記と集合内包表記
print("4. 辞書と集合")
print({name: price * 2 for name, price in prices.items()})
snacks = ["魚", "肉", "魚"]
unique = {snack for snack in snacks}
print(sorted(unique))

# 5. 表示だけが目的なら通常のfor文を使う
print("5. 表示だけならfor文")
for snack in snacks:
    print(snack)
