# greet라는 이름의 함수를 만들어 둡니다.
def greet(name, age):
    # 호출될 때마다 이 문장이 실행됩니다.
    print(f"{name}님, 안녕하세요!")
    if age > 19 :
        print("성인입니다.")

# 함수 이름 뒤에 괄호를 붙이면 실행됩니다.
# greet("ㅂㅂ")
greet('철수', 20)

def add(a, b):
    # 전달받은 두 수를 더한 결과를 돌려줍니다.
    return a + b

print(add(100,99))

def check_score(score):
    # 범위를 벗어나면 즉시 오류 메시지를 반환합니다.
    if not 0 <= score <= 100:
        return "잘못된 점수"
    if score >= 60:
        return "합격"
    return "불합격"

print(check_score(59))