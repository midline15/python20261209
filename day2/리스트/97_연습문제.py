# 입력받은 전체 숫자를 저장할 리스트
numbers = []

# 숫자의 종류에 따라 각각 저장할 리스트
positive = []
negative = []
zero = []

orders=["첫", "두", "세", "네", "다섯", "여섯", "일곱"]
for order in orders:
    number = int(input(f"{order} 번째 숫자:"))
    numbers.append(number)
    if number > 0:
        positive.append(number)
    elif number == 0:
        zero.append(number)
    else:
        negative.append(number)

print(f"""
===== 숫자 분류 결과 =====
전체 숫자: {numbers}

양수: {positive}
양수 개수: {len(positive)}

음수: {negative}
음수 개수: {len(negative)}

0: {zero}
0의 개수: {len(zero)}""")