import random
random.seed(1)

# 1. サイコロを3回ふる
print("1. サイコロ")

for i in range(3):
    number = random.randint(1, 6)
    print(number)

# 2. リストの中からくじを1つ選ぶ
print("2. くじ引き")

lots = ["大吉", "中吉", "小吉"]
result = random.choice(lots)
print(result)

# 3. カードの並び順を変える
print("3. カードの並べ替え")

cards = ["A", "B", "C", "D", "E"]
random.shuffle(cards)
print(cards)

# 4. カードの中から2枚を選ぶ
print("4. カードを2枚選ぶ")

selected = random.sample(cards, 2)
print(selected)

# 元のリストも確認する
print(cards)
