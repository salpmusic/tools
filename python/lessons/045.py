# おやつのデータと計算をまとめる
class Snack:
    def __init__(self, name, price, count):
        self.name = name
        self.price = price
        self.count = count

    def cost(self):
        return self.price * self.count


# おやつ代の合計を求める関数
def total_cost(snacks):
    total = 0
    for snack in snacks:
        total += snack.cost()
    return total


# おやつのリストと予算の辞書を作る
snacks = [Snack("かつお", 120, 2), Snack("ささみ", 150, 3)]
settings = {"budget": 1000}
budget = settings["budget"]

# 1. おやつの一覧を表示する
print("1. おやつの一覧")
for snack in snacks:
    print(f"{snack.name}：{snack.price}円 × {snack.count}個 = {snack.cost()}円")

# 2. 合計と予算を表示する
print("2. おやつ代の集計")
total = total_cost(snacks)
print(f"合計：{total}円")
print(f"予算：{budget}円")

# 3. 予算と比べる
print("3. 予算の確認")
if total <= budget:
    print(f"残り：{budget - total}円")
else:
    print(f"予算を{total - budget}円超えています。")
