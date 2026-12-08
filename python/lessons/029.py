# 1. 文字を置き換える
print("1. 文字を置き換える")

text = "apple,banana,orange"
result = text.replace(",", "-")

print(result)

# 2. 言葉を置き換える
print("\n2. 言葉を置き換える")

text = "I like apples."
result = text.replace("apples", "oranges")

print(result)

# 3. 元の文字列は変わらない
print("\n3. 元の文字列は変わらない")

print("元の文字列:", text)
print("置き換えた文字列:", result)

# 4. すべて置き換える
print("\n4. すべて置き換える")

text = "cat cat cat"
result = text.replace("cat", "dog")

print(result)

# 5. 置き換える回数を指定する
print("\n5. 置き換える回数を指定する")

print(text.replace("cat", "dog", 1))
print(text.replace("cat", "dog", 2))

# 6. 置き換える文字がない場合
print("\n6. 置き換える文字がない場合")

text = "Hello Python"
result = text.replace("Java", "BASIC")

print(result)
