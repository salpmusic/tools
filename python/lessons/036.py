# 第36回：ファイルに書く

# ファイルを作り、文字を書き込む
with open("diary.txt", "w", encoding="utf-8") as f:
    f.write("今日は晴れです。\n")
    f.write("散歩に行きました。\n")

# 書き込んだ内容を読み返す
print("1. 書き込んだ内容")

with open("diary.txt", "r", encoding="utf-8") as f:
    print(f.read(), end="")

# ファイルの最後に文字を書き足す
with open("diary.txt", "a", encoding="utf-8") as f:
    f.write("明日も楽しみです。\n")

# 追記したあとの内容を読み返す
print("2. 追記したあとの内容")

with open("diary.txt", "r", encoding="utf-8") as f:
    print(f.read(), end="")
