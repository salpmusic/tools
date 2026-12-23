import datetime

# 1. 日付を作る
print("1. 日付を作る")

birthday = datetime.date(2026, 12, 24)

print(birthday)
print(birthday.year, birthday.month, birthday.day)

# 2. 日付と時刻を作る
print("2. 日付と時刻を作る")

meeting = datetime.datetime(2026, 12, 24, 10, 30)

print(meeting)
print(meeting.hour, meeting.minute)

# 3. 表示の形を変える
print("3. 表示の形を変える")

print(birthday.strftime("%Y年%m月%d日"))
print(meeting.strftime("%H時%M分"))

# 4. 何日後かを求める
print("4. 何日後かを求める")

start = datetime.date(2026, 12, 24)

print(start + datetime.timedelta(days=10))

# 5. 日付の差を求める
print("5. 日付の差を求める")

event = datetime.date(2027, 1, 1)
difference = event - start

print(f"行事まであと{difference.days}日")
