# 動物に共通するクラスを作る
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f"{self.name}は{self.age}歳です。")

    def speak(self):
        print(f"{self.name}が鳴きます。")


# Animalを引き継ぐねこのクラス
class Cat(Animal):
    pass


# Animalを引き継ぐいぬのクラス
class Dog(Animal):
    # いぬのメソッドを追加する
    def walk(self):
        print(f"{self.name}は散歩に行きます。")

    # 鳴き方を変更する
    def speak(self):
        print(f"{self.name}：ワンワン")


# 1. 親クラスの初期化を引き継ぐ
print("1. 親クラスの初期化を引き継ぐ")

tama = Cat("たま", 3)
pochi = Dog("ポチ", 5)

print(tama.name, tama.age)
print(pochi.name, pochi.age)

# 2. 親クラスのメソッドを使う
print("2. 親クラスのメソッドを使う")

tama.show()
pochi.show()

# 3. 追加したメソッドを使う
print("3. 追加したメソッドを使う")

pochi.walk()

# 4. オーバーライドしたメソッドを使う
print("4. オーバーライドしたメソッドを使う")

animal = Animal("動物", 2)

animal.speak()
tama.speak()
pochi.speak()
