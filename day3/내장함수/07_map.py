text = "10 20 30"
parts = text.split()

print(parts)
# 먼저 반복문으로 하나씩 정수로 바꿉니다.
numbers = []
for part in parts:
    numbers.append(int(part))
print(numbers)

# map을 사용하면 동일한 변환을 간단하게 작성합니다.
numbers = list(map(int, parts))
print(numbers)
print(sum(numbers))

# 입력값 두 개를 정수로 바꾸고 언패킹합니다.
a, b = map(int, "7 8".split())
print(a + b)