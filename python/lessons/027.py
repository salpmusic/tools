# 1. breakで繰り返しを途中で終える
print("1. breakの基本")

for i in range(1, 6):
    if i == 3:
        break
    print(i)

print("繰り返し終了")

# 2. continueで処理を飛ばす
print("\n2. continueの基本")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("繰り返し終了")

# 3. 目的の値が見つかったら終える
print("\n3. 目的の値を探す")

names = ["田中", "佐藤", "鈴木", "高橋"]

for i, name in enumerate(names, start=1):
    if name == "鈴木":
        print(f"{i}番目に{name}さんが見つかりました")
        break

# 4. 条件に合わない値を飛ばす
print("\n4. 60点以上の点数を表示する")

scores = [80, 45, 90, 55, 70]

for score in scores:
    if score < 60:
        continue
    print(score)

# 5. while文でbreakを使う
print("\n5. while文とbreak")

count = 1

while count <= 5:
    if count == 4:
        break
    print(count)
    count += 1

print("繰り返し終了")
