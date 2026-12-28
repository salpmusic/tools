# ねこのクラスを作る
class Cat:
    # 名前と年齢の初期値を設定する
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # 名前と年齢を表示する
    def show(self):
        print(f"{self.name}は{self.age}歳です。")

    # 受け取った言葉を表示する
    def greet(self, message):
        print(f"{self.name}：{message}")

    # 年齢を1つ増やす
    def birthday(self):
        self.age += 1


# 1. 初期値を設定する
print("1. 初期値を設定する")

tama = Cat("たま", 3)
mike = Cat("みけ", 5)

print(tama.name, tama.age)
print(mike.name, mike.age)

# 2. メソッドを呼び出す
print("2. メソッドを呼び出す")

tama.show()
mike.show()

# 3. メソッドに値を渡す
print("3. メソッドに値を渡す")

tama.greet("こんにちは")
mike.greet("おはよう")

# 4. メソッドで属性を変更する
print("4. メソッドで属性を変更する")

tama.birthday()

tama.show()
mike.show()
