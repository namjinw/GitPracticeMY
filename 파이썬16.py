ansent = [2, 5]
nobook = [7]
for student in range(1, 11):
    if student in ansent:
        continue
    elif student in nobook:
        print("조심해라 진짜")
    print("{}아, 계속 공부하자".format(student))