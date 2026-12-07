# 1. 空白で文字列を分ける
print("1. 空白で分ける")

text = "apple orange banana"
words = text.split()
print(words)

# 2. カンマで文字列を分ける
print("\n2. カンマで分ける")

text = "りんご,みかん,バナナ"
fruits = text.split(",")
print(fruits)

# 3. 分けた文字列を順に表示する
print("\n3. 順に表示する")

for fruit in fruits:
    print(fruit)

# 4. リストの文字列をつなぐ
print("\n4. 文字列をつなぐ")

result = "・".join(fruits)
print(result)

result = " / ".join(fruits)
print(result)

# 5. 前後の余分な空白を取り除く
print("\n5. 前後の空白を取り除く")

text = "  こんにちは  \n"
clean_text = text.strip()
print(f"[{clean_text}]")

# 6. 文字列を分けて、別の区切りでつなぐ
print("\n6. 区切りを変える")

text = "赤,青,黄色"
colors = text.split(",")
result = " / ".join(colors)
print(result)
