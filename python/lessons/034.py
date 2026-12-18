# 1. 英字を大文字・小文字に変える
print("1. 大文字と小文字")

text = "Hello Python"

print(text.upper())
print(text.lower())
print(text)

# 2. 大文字と小文字を区別せずに比べる
print("\n2. 文字列の比較")

word1 = "Python"
word2 = "python"

if word1.lower() == word2.lower():
    print("同じ言葉です")

# 3. 前後の余分な空白を取り除く（復習）
print("\n3. 空白を取り除く")

name = "  Alice  "

print(f"[{name}]")
print(f"[{name.strip()}]")

# 4. 文字列の中から言葉を探す
print("\n4. 言葉を探す")

message = "Hello Python"

print(message.find("Hello"))
print(message.find("Python"))
print(message.find("BASIC"))

# 5. 指定した言葉で始まっているか調べる
print("\n5. 始まりの言葉を調べる")

print(message.startswith("Hello"))
print(message.startswith("Python"))

# 6. リストと組み合わせる
print("\n6. 名前を探す")

names = ["Alice", "Bob", "Anna", "Alex"]

for name in names:
    if name.startswith("A"):
        print(name)
