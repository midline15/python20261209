age = 20
name = "홍길동"
print(age+10)
# print(name+10)
user_name = "김철수"
user_age = 30
print(user_name, user_age)
print(type(user_name))
print(type(20).__name__)
print(type(True))
print(type(None))
balance = -5000
count = 0
# 밑줄은 큰 숫자를 읽기 쉽게 구분합니다.
price = 1_000_000
print(age, balance, count, price)
print(2 ** 100)
# /는 정수끼리 계산해도 실수를 반환합니다.
print(10 / 2)
# //는 내림 나눗셈입니다.
print(10 // 3)
print(-10 // 3)
# 정수와 실수를 더하면 실수가 됩니다.
print(10 + 0.5)
# 컴퓨터의 이진 부동소수점 표현 때문에 오차가 생길 수 있습니다.
print(0.1 + 0.2)
# round()로 소수 둘째 자리까지 반올림한 값을 얻습니다.
print(round(0.1 + 0.2, 2))
# 따옴표 종류를 다르게 사용하면 문장 안에 따옴표를 넣을 수 있습니다.
print("I'm a student")
# 역슬래시 n은 줄바꿈을 뜻합니다.
print("안녕하세요\n반갑습니다")
# 세 개의 따옴표는 여러 줄 문자열을 만들 수 있습니다.
message = """
안녕하세요
파이썬
재밌다
ㅋㅋㅋ
"""
print(message)

print("*"*20)
# len()은 문자열의 길이를 알려줍니다.
print(len("Python"))
# 인덱스는 0부터 시작합니다.
print("Python"[0])
print("Python"[-1])
# f를 붙이고 중괄호 안에 변수를 넣으면 값이 들어갑니다.
print(f"""제 이름은 {name}이고 나이는 {age}살입니다.
내년에는 {age + 1}살입니다.""")
# print(f"내년에는 {age + 1}살입니다.")
# input()은 숫자를 입력해도 문자열을 반환합니다.
age_text = input("나이를 입력하세요: ")
age = int(age_text)
print(f"내년 나이: {age + 1}")