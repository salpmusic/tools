# 1. def と lambda を比べる
print("1. def と lambda")

def double(n):
    return n * 2

print(double(5))
print((lambda n: n * 2)(5))

# 2. def で並べ替えの基準を指定する
print("2. def を使った並べ替え")
cats = [("ミケ", 80), ("タマ", 60), ("クロ", 90)]

def get_score(cat):
    return cat[1]

print(sorted(cats, key=get_score))

# 3. lambda で同じ並べ替えをする
print("3. lambda を使った並べ替え")
print(sorted(cats, key=lambda cat: cat[1]))

# 4. 辞書のリストを値段順に並べる
print("4. 商品の値段順")
products = [
    {"name": "パン", "price": 150},
    {"name": "りんご", "price": 100},
    {"name": "牛乳", "price": 200}
]

for product in sorted(products, key=lambda p: p["price"]):
    print(product["name"], product["price"])

# 5. 値段の高い順に並べる
print("5. 商品の値段が高い順")
for product in sorted(products, key=lambda p: p["price"], reverse=True):
    print(product["name"], product["price"])

# 6. 文字列の長さ順に並べる
print("6. 英単語の長さ順")
words = ["apple", "cat", "bird"]
print(sorted(words, key=lambda word: len(word)))
