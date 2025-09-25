import keyword
import datetime
import calendar

#달력보기

print(calendar.month(2009,8))

# 에약어 확인
# print(keyword.kwlist)

#datetime함수

# today = datetime.date.today()
# print(today.year)
# print(today.month)
# print(today.day)

# y = today.year
# m = today.month
# d = today.day

# print("오늘은 " + str(y) + "년 " + str(m) + "월 " + str(d) + "일입니다")

# now = datetime.datetime.now()

# print(now)

# h = now.hour
# mi = now.minute
# s = now.second
# print("지금은 " + str(h) + "시 " + str(mi) + "분 " + str(s) + "초입니다")

# # food =                     <=  이스케이프콛코드

# food = "Python\'s favorite food is perl"
# print(food)
# say = "\"Python is very easy.\" he says."
# print(say)

# #food변수값 대문자로 출력하세요
# print(food.upper())

# #say변수값 소문자로 출력하세요
# print(say.lower())
# print(say.title())

# #claculator 계산기 만들기

# num1 = int(input("첫 번째 수 입력: "))
# num2 = int(input("두 번째 수 입력: "))

# add_result = num1 + num2
# sub_result = num1 - num2
# mul_result = num1 * num2
# div_result = num1 / num2


# print("덧셈 결과:" , add_result)
# print("뺼셈 결과:" , sub_result)
# print("곱셈 결과:" , mul_result)
# print("나눗셈셈 결과:" , round(div_result, 2))

# pi = 3.9415926535

# #round 반올림
# print(round(pi, 2)) #소수점 둘째자리까지 출력(세째자리에서 반올림)
# print(round(pi))
# print(round(pi,5))
# print(round(pi,0))