visitors = [
    ("민수", 25),
    ("지영", 12),
    ("수빈", 7),
    ("현우", 67),
    ("지민", 17)
]
def get_price(age):
    if age < 8:
        return 0
    elif 8 <= age <19:
        return 10000
    elif 19 <= age <65:
        return 20000
    elif age >= 65:
        return 5000
total = 0
free = 0
print("""
===== 놀이공원 입장료 안내 =====
""")
for name, age in visitors:
    print(f"{name} ({age}세): ", end="")
    price = get_price(age)
    if price == 0:
        print("무료")
        free +=1
    else:
        print(f"{price:,}원")
        total += price

print(f"""
===== 입장료 정산 =====

전체 방문객: {len(visitors)}명
무료 입장객: {free}명
총 입장료: {total:,}원
""")