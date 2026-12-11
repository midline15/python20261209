list=[1,2,3]
print(len(list))

def add(a: int, b: int) -> int:
    """두 정수를 더한 결과를 반환합니다."""
    return a + b

print(add(10, 20))
print(add.__doc__)
# 타입 힌트가 있어도 실행 시 자동 검사하지 않습니다.
print(add("안녕", "하세요"))