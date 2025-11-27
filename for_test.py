# 제어문 - 선택문
# 복습 주사위게임
'''
import random

a = random.randint(1,6)
b = random.randint(1, 6)

print("a값:", a)
print("b값:", b)

if a % 2 == 1 and b % 2 == 1:
    print((a ** 2) + b)
elif a % 2 == 0 and b % 2 == 0:
    print(abs(a) - abs(b))
else:
    print(2 * (a + b))


# 제어문 - 반복문 for  while

# 1. 문자열을 이용한 반목분

hi = "안녕하세요"
for ch in hi:
    print(ch, end='')


korea = "나는 인평자동차고등학교 AI소프트웨워과 1학년 1반 4번 남진우 입니다."
count = 0
# for i in korea.split(" "):
#     print(i)
for i in korea:
    if i == " ":
        print()
    else:
        print(i, end='')


# 2. range를 활용한 for

import turtle
# 삼각형 만들기
for i in range(3):
    turtle.forward(100),
    turtle.left(120)


import turtle
n = int(input("몇 각형을 그릴꺼니?: "))

for i in range(n):
    turtle.forward(100),
    turtle.left(360 / n)


for i in range(3, 500, 3):
    print(i, end='/')


# for문을 이용하여 23부터 40까지 출력하시오

for i in range(23, 41):
    print(i, end=' ')
'''
# for문을 이용하여 97부터 77까지 출력하시오

for i in range(97, 76, -1):
    print(i, end=' ')