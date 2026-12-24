# 1. ローカル変数
print("1. ローカル変数")

def show_cat():
    cat = "たま"
    print(cat)

show_cat()

# 2. グローバル変数を読む
print("2. グローバル変数を読む")

name = "みけ"

def show_name():
    print(name)

show_name()

# 3. 同じ名前の変数
print("3. 同じ名前の変数")

def another_cat():
    name = "しろ"
    print("関数の中:", name)

another_cat()
print("関数の外:", name)

# 4. global を使う
print("4. global を使う")

score = 10

def add_score():
    global score
    score = score + 5

add_score()
print(score)

# 5. 引数と戻り値を使う
print("5. 引数と戻り値を使う")

def add_points(points):
    return points + 5

score = 10
score = add_points(score)
print(score)
