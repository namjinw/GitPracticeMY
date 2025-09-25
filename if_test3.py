#제어문 - 선택문 연습 if  if~else if~elif~else

#홀짝 판별 % 
'''
num = 5

if num % 2 == 0:
    print("짝수입니다") # 조건이 참일때 실행
else:
    print("홀수입니다.")

total = 6

if total <= 4:
    print("추가비용이 없습니다.")
else:
    print("추가비용 1인당 1만원 입니다.")



total = 9

if total <= 4:
    print("추가비용이 없습니다.")
elif total == 5:
    print("추가비용은 1만원 입니다.")
elif total == 6:
    print("추가비용은 2만원 입니다.")
elif total == 7:
    print("추가비용은 3만원 입니다.")
elif total == 8:
    print("추가비용은 4만원 입니다.")
else:
    print("최대 입장인원은 8명 입니다..")

# 간소화


total = 7

if total <= 4:
    print("추가비용이 없습니다.")
elif 5 < total <= 8:
    print("추가비용은", total - 4, "만원 입니다.")
else:
    print("최대 입장인원은 8명 입니다..")



# 소수점 표현 포메팅 round() 출력 포메팅

print(round(5.6666, 2)) # 5.67
print(round(5.25783, 4)) #5.2578
print(round(5.7777, 0)) # 6.0
print(round(5.7777)) # 6

# 출력 포메팅

print("{:.2f}".format(3.5555)) # 3.56
print("{:.3f}".format(3.2567)) # 3.257
print("{:.0f}".format(3.5555)) # 4


print("{1:.2f}과{0:.3f}".format(3.5555, 3.7777))
    # 3.78과 3.556 으로 출력하시오
print("{0}과{0}".format(3.5555, 3.7777))

money = int(input("가지고 있는 돈은 얼마인가요?"))

if money >= 20000:
    print("탕수육 먹어요")
elif money >= 10000:
    print("쟁반짜장 먹자")
elif money >= 6000:
    print("해물짬뽕 어때")
elif money >= 4000:
    print("짜장면 먹지 뭐")
else:
    print("단무지나 먹어야겠단")



score = [85, 92, 78, 95, 88]

print("입력된 점수: ", score)
print("전체학생수: ", len(score), "명")

if len(score)> 0:
    max_score = max(score)
    min_score = min(score)
    tot_score = sum(score)
    avg_score = sum(score) / 5

    print("최고 점수:", max_score, "점")
    print("최저 점수:", min_score, "점")
    print("총합 점수:", tot_score, "점")
    print("평균 점수:", "{:.2f}".format(avg_score), "점")
else:
    print("입력된 점수가 없습니다.")
'''

#점수에 따른 학점 판단
score = int(input("점수 입력: "))

if score >= 90:
    print("A학점 입니다.")
elif score >= 80:
    print("B학점 입니다.")
elif score >= 70:
    print("C학점 입니다.")
elif score >= 60:
    print("D학점 입니다.")
else:
    print("F학점입니다.")