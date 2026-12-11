orders = [
    ("민수", 8000, 12000),
("지영", 15000, 9000, 18000),
("수빈", 7000),
("현우", 12000, 15000, 8000, 20000)
]

def calculate_order(name, *prices):
    total = sum(prices)
    sale = 0
    if total >= 50000:
        sale = total // 10
    elif 30000 <= total < 50000:
        sale = total // 20
    else:
        sale = 0

    print(f"""
손님 이름: {name}
주문 개수: {len(prices)}개
총 주문 금액: {total:,}원
할인 금액: {sale:,}원
최종 결제 금액: {(total-sale):,}원
""")

print("""
===== 주문 내역 =====
""")

for name,*prices in orders:
    calculate_order(name, *prices) # prices는 리스트, *prices로 언패킹