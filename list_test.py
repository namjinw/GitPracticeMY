# 리스트 변수 [] 여러개의 값 저장 가능, 변경가능

'''
h = ['lee', 17, 172, 5, True]
i=[]
print(type(h))
print(type(i))
'''

singer = ["카리나", "윈터", "안유진", "설윤", "송하영", "아이유"]
print(singer)

#append() 값 추가
singer.append("저스틴 킹")
print(singer)

#remove() 값 추가
singer.remove("윈터")
print(singer)
singer.remove("설윤")
print(singer)

#insert() 값 삽입 원하는 위치에
singer.insert(2, "정유환")
print(singer)

#pop() 원하는 위치의 값 삭제 4번지값 삭제
singer.pop(4)
print(singer)

singer.pop(1)
singer.pop(2)
print(singer)
singer.clear()
print(singer)

fruit = ["사과", "참외", "수박", "레몬", "오렌지"]

print(type(fruit))
fruit.append("두리안")
print(fruit)
fruit.remove("레몬")
print(fruit)
fruit.pop(3)
print(fruit)
fruit.insert(2, "포도")
print(fruit)

#sort()
fruit.sort()
print(fruit)

score = [90.2, 78.6, 89.5, 67.8, 60.2, 99.5, 53.2]

score.sort(reverse=True)
print(score)

#random() 함수
import random
x = random.random()
print(x)

x= [1, 2, 3, 4, 5, 6, 7, 8]
random.shuffle(x) #shuffle 값 섞기
print(x)
y = random.choice(x) #choice 1개 선택
z = random.sample(x,3) #sample 정해진 개수 만큼 뽑기
num = random.randint(1, 18)
print(num)