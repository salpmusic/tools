# 1. 集合を作る
print("1. 集合を作る")

numbers = {1, 2, 2, 3}
print(sorted(numbers))

# 2. リストから集合を作る
print("2. リストから集合を作る")

fruits = ["りんご", "バナナ", "りんご", "みかん", "バナナ"]
fruit_set = set(fruits)

print("リスト:", fruits)
print("集合:", sorted(fruit_set))
print("果物の種類:", len(fruit_set))

# 3. 値を追加する
print("3. 値を追加する")

fruit_set.add("いちご")
fruit_set.add("りんご")
print(sorted(fruit_set))

# 4. 値が含まれているか調べる
print("4. 値が含まれているか調べる")

print("りんご" in fruit_set)
print("ぶどう" in fruit_set)

# 5. 値を取り除く
print("5. 値を取り除く")

fruit_set.remove("バナナ")
fruit_set.discard("みかん")
fruit_set.discard("ぶどう")
print(sorted(fruit_set))

# 6. 2つの集合を比べる
print("6. 2つの集合を比べる")

group_a = {1, 2, 3}
group_b = {3, 4, 5}

print("A:", sorted(group_a))
print("B:", sorted(group_b))

print("和集合:", sorted(group_a | group_b))
print("積集合:", sorted(group_a & group_b))
print("差集合 A - B:", sorted(group_a - group_b))
print("差集合 B - A:", sorted(group_b - group_a))
