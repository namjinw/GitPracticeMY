def 자기소개(name, age, languge):
    print("이름은 {0}야, 그리고 나이는 {1}살이고, 좋아하는 언어는 {2}야".format(name, age, languge))
자기소개("남진우", 17, "자바")
자기소개(name="남건우", languge="파이썬", age=19)

# def programer(name, lang1, lang2, lang3, lang4, lang5):
#     print("{0}이고 다룰수 있는 언어는 ".format(name), end=" ")
#     print(lang1, lang2, lang3, lang4, lang5)

def programer(name, *languege):
    print("{0}이고 다룰수 있는 언어는 ".format(name), end=" ")
    for lang in languege:
        print(lang, end=" ")
    print()

programer("남진우", "자바", "파이썬", "c#", "C", "자바스크립트")
programer("남진우", "c#", "C")

def function_F():
    print("이것이 파이썬 함수야")
function_F()

def 돈(balance, money):
    print("{}이 입금되었습니다!".format(balance + money))

def 출금(출금액, 잔액):
    if 출금액 <= 잔액:
        print("{0}원 출금하셨습니다.".format(출금액))
    else:
        print("잔액부족입니다, 현재 잔액은{0}원 입니다.".format(잔액))

def 출금입력():
    x = int(input("얼마를 출력 하시겠습니까: "))
    출금(x, 1000)
def 이체():
    돈(0, 1000)
이체()
출금입력()