# 제어문 - 조건문(선택문)

# 홀짝 판별

# 1. 단일 조건: 짝수면 *과 수출력, 홀수면 수만 출력

num = int(input('자연수 입력 : '))
'''
if num % 2 == 0:  # 짝수라면
    print("*", end="")
print(num)
'''
# 2. 이중조건

if num % 2 == 0:
    print("짝수입니다")
else:
    print("홀수입니다")

# 나이를 입력받아 나이가 17살이상이면 "다 컸네" 출력 "넌 아직 어려" 출력

age = int(input("나이 입력 : "))

if age > 17:
    print("다 컸네")
else:
    print("넌 아직 어려")