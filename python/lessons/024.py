# 1. タプルを作る
print("1. タプルを作る")

position = (10, 20)

print(position)

# 2. タプルから値を取り出す
print("\n2. タプルから値を取り出す")

print(position[0])
print(position[1])

# 3. 複数の変数に値を取り出す
print("\n3. 複数の変数に値を取り出す")

x, y = position

print(f"x = {x}")
print(f"y = {y}")

# 4. forでタプルの値を取り出す
print("\n4. forでタプルの値を取り出す")

colors = ("red", "green", "blue")

for color in colors:
    print(color)

# 5. タプルを使って商品情報をまとめる
print("\n5. タプルを使って商品情報をまとめる")

product = ("りんご", 120, 5)

name, price, stock = product

print(f"商品名: {name}")
print(f"単価: {price}円")
print(f"在庫: {stock}個")
print(f"合計: {price * stock}円")

# 6. 要素が1つだけのタプル
print("\n6. 要素が1つだけのタプル")

numbers = (100,)

print(numbers)
print(len(numbers))
