# 第26回：enumerate
names = ["りんご", "みかん", "バナナ"]

# 1. rangeとlenを使って番号と値を取り出す
print("1. rangeとlenを使う")
for i in range(len(names)):
    print(i, names[i])

# 2. enumerateを使って番号と値を取り出す
print("\n2. enumerateを使う")
for i, name in enumerate(names):
    print(i, name)

# 3. 番号と値の組を確認する
print("\n3. 番号と値の組")
pairs = list(enumerate(names))
print(pairs)

# 4. 番号を1から始める
print("\n4. 番号を1から始める")
for i, name in enumerate(names, start=1):
    print(f"{i}. {name}")
