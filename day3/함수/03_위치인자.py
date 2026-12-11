# 위치, 키워드 인자

def profile(name, age):
    print(f"{name}: {age}세")

profile("민수", 20)
profile(age=21, name="유나")
# profile(age=22, "미나") #위치 인수는 키워드 인수 뒤에 나타날 수 없습니다.

def greet(name, message="안녕하세요"):
    print(f"{name}님, {message}!")

greet("김철수")
greet("ggg","zzzzz")

def add_item(item, items=None):
    # 전달된 리스트가 없을 때마다 새 리스트를 만듭니다.
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("사과"))
print(add_item("바나나"))