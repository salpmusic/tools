# 1. 文字列を整数に変換する
print("1. 文字列を整数に変換する")

try:
    number = int("abc")
    print(number)
except ValueError:
    print("整数に変換できませんでした。")

print("処理を続けます。")

# 2. 割り算のエラーに対応する
print("\n2. 割り算のエラーに対応する")

try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("0で割ることはできません。")

print("処理を続けます。")

# 3. for文と組み合わせる
print("\n3. for文と組み合わせる")

values = ["10", "abc", "20", "3.5", "30"]
total = 0

for value in values:
    try:
        number = int(value)
        total += number
        print(f"{value} を整数に変換しました。")
    except ValueError:
        print(f"{value} は整数に変換できません。")

print(f"合計：{total}")
print("すべての処理が終わりました。")
