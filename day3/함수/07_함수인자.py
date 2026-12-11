def double(*n):
    return [x * 2 for x in n]

def apply(func, *value):
    # 전달받은 함수를 value에 적용합니다.
    return [func(int(v)) for v in value]

print(apply(double, 5,6,7,8))
print(list(map(double, [1, 2, 3])))