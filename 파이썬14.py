for i in [1, 2, 3, 4, 5]:
    print("대기번호: {0}". format(i))

for i in range(5): # 값의 범위 == 1,2,3,4,5
    i += 1
    print("대기번호: {0}". format(i))

for i in range(1, 6):
    print("대기번호: {0}". format(i))

name = ["남진우", "최정원", "정유환", "이주한", "오은준", "정세은"]
for masage in name:
    print("{0}, 오늘 기능반 안한대". format(masage))