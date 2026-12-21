import math

# 1. 平方根を求める
print("1. 平方根")

print(math.sqrt(9))
print(math.sqrt(16))
print(round(math.sqrt(2), 2))

# 2. 小数を切り捨てる・切り上げる
print("\n2. 切り捨てと切り上げ")

x = 3.7

print(math.floor(x))
print(math.ceil(x))

# 3. 円の面積を求める
print("\n3. 円の面積")

radius = 5
area = radius * radius * math.pi

print(round(math.pi, 2))
print(round(area, 2))

# 4. リストと組み合わせる
print("\n4. リストと組み合わせる")

numbers = [9, 16, 25]

for n in numbers:
    print(f"{n} の平方根: {math.sqrt(n)}")
