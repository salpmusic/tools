books = [
    {"title": "星の地図", "pages": 120},
    {"title": "猫の散歩", "pages": 80},
    {"title": "花の図鑑", "pages": 150},
]

print("1. forとappendで本の題名を集める")
titles = []
for book in books:
    titles.append(book["title"])
print(titles)

print("2. リスト内包表記で本の題名を集める")
# 本を1冊ずつ取り出し、その題名を新しいリストに入れる
titles = [book["title"] for book in books]
print(titles)

print("3. 100ページ以上の本の題名を集める")
# 条件を満たす本の題名だけを入れる
long_titles = [book["title"] for book in books if book["pages"] >= 100]
print(long_titles)
