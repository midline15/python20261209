# message = "함수 밖"

# def show():
#     message = "함수 안"  # 별도의 지역변수를 만듭니다.
#     print(message)

# show()
# print(message)

# tax_rate = 0.1

# def tax(price):
#     # 함수 밖의 값을 읽어서 계산합니다.
#     return price * tax_rate

# print(tax(1000))

count = 0

def increase():
    # global은 모듈의 전역 이름을 다시 대입할 때 사용합니다
    global count
    count += 1

increase()
print(count)


def outer():
    count = 0
    def inner():
        # nonlocal은 중첩 함수에서 바로 바깥쪽 함수 등의 기존 지역 이름을 다시 대입할 때 사용합니다.
        nonlocal count
        count += 1
    inner()
    inner()
    return count

print(outer())