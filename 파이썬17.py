student = [1, 2, 3, 4, 5]
print(student)
student = [i + 100 for i in student]
print(student)

name = ["남진우", "그냥 코딩할꺼야", "놀고싶어"]
print(name)
name = [len(i) for i in name]
print(name)

tag = ["button", "jinwoo", "a"]
print(tag)
tag = [i.upper() for i in tag]
print(tag)
tag = [i.lower() for i in tag]
print(tag)