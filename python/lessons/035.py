# 練習用のファイルを用意する
with open("memo.txt", "w", encoding="utf-8") as f:
    f.write("朝はコーヒーを飲む\n")
    f.write("昼は本を読む\n")
    f.write("夜は音楽を聴く\n")

# 1. ファイル全体を読む
print("1. ファイル全体を読む")

with open("memo.txt", "r", encoding="utf-8") as f:
    text = f.read()

print(text.strip())

# 2. ファイルを1行ずつ読む
print("\n2. ファイルを1行ずつ読む")

with open("memo.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

# 3. 行番号を付けて表示する
print("\n3. 行番号を付けて表示する")

with open("memo.txt", "r", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")
