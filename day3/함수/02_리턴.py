# 두개 이상의 값 리턴 가능(튜플)

def calculate(a, b):
    return a + b, a - b

result = calculate(10, 3)
print(result)
print(type(result))
# 튜플의 두 값을 각각 다른 변수에 저장합니다.
total, difference = calculate(10, 3)
print(total, difference)