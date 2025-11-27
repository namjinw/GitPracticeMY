# 제어문 = 조건문 (선택문)  if     if~else        if~elif~else

# 1. 단일선택문(if)

# 2-1. 이중 선택문(if~else) 홀짝 판별

'''
num = int(input("자연수 입력 : ")) # 4
if num % 2 == 0:
    print('*', end='') # 홀짝판별
print(num)

num = int(input("자연수 입력 : ")) # 4
if num % 2 == 0:
    print('짝수입니다.') # 짝수라면
else:
    print('홀수입니다.') # 홀수라며
print(num)


## 2-2. 나이 판별

age = int(input("나이 입력 : "))

if age >= 17:
    print("다 컸네")
else:
    print("넌 아직 어려")



# 2-3. 점수를 입력받아 60점 이상이면 합격 그렇지 않으면 불합격 출력

score = int(input("점수 입력 : "))

if score >= 60:
    print("합격")
    print("신난다")
else:
    print("불합격")
    print("ㅜㅜ")
print("화이팅하자")


# 3-1. 다중 선택문 if~elif~else
# 나이가 8세미만은 "유아" 8세이상 19세 이하 "학생" 그 외에는 "성인"

age = int(input("나이 입력 : "))

if 8 <= age <= 19: # age >= and age <= 19
    print("학생")
elif age < 8:
    print("유아")
else:
    print("성인")



# 3-2. 요일별 게임조건 일용일 게임 열판하기 토요일 밤새서 게임하기 평일 물 한잔하기 공부해야지 => 공부하기

today = input("요일 입력 : ")

if  today == "일요일":
    print("게임 열판하기", end='')
elif today == "토요일":
    print("밤새서 게임해야지", end='')
else:
    print("한잔하고 공부해야지", end='')
print(" -> 공부시작")

'''

# 3-2. 요일별 게임조건 일용일 게임 열판하기 토요일 밤새서 게임하기 평일 물 한잔하기 공부해야지 => 공부하기

total = int(input("투숙객 수 입력하세요 : "))

if  total <= 4:
    print("추가비용 없습니다")
elif 4 < total <= 8:
    print("추가비용은", (total - 4) * 10000 , "원 입니다.")
else:
    print("입장인원은 최대 8명 입니다.")