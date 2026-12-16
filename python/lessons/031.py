# 1. 名前を入力する
print("1. 名前を入力する")

name = input("名前を入力してください：")
print(f"こんにちは、{name}さん！")

# 2. 年齢を入力して計算する
print("\n2. 年齢を入力して計算する")

age_text = input("年齢を入力してください：")
age = int(age_text)

print(f"来年は{age + 1}歳ですね。")

# 3. 身長を入力して計算する
print("\n3. 身長を入力して計算する")

height = float(input("身長をcmで入力してください："))
height_m = height / 100

print(f"身長は{height_m}mです。")

# 4. 数値を文字列に変換する
print("\n4. 数値を文字列に変換する")

number = 100
message = "合計：" + str(number) + "円"

print(message)
