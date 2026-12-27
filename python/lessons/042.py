# ねこのクラスを作る
class Cat:
    pass


# 1. インスタンスを作る
print("1. インスタンスを作る")

tama = Cat()
mike = Cat()

# 2つは同じインスタンスか
print(tama is mike)

# 2. 属性を持たせる
print("2. 属性を持たせる")

tama.name = "たま"
tama.age = 3

mike.name = "みけ"
mike.age = 5

print(tama.name, tama.age)
print(mike.name, mike.age)

# 3. 属性を変更する
print("3. 属性を変更する")

tama.age = 4

print(tama.name, tama.age)
print(mike.name, mike.age)

# 4. 関数とリストを使う
print("4. 関数とリストを使う")


def show_cat(cat):
    print(f"{cat.name}は{cat.age}歳です。")


cats = [tama, mike]

for cat in cats:
    show_cat(cat)
