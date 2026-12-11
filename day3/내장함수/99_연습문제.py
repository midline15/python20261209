names = "키보드,마우스,모니터,스피커"
prices = "35000,15000,180000,25000"
quantities = "2,3,1,2"

names = names.split(",")
prices = list(map(int,prices.split(",")))
quantities = list(map(int,quantities.split(",")))
orders={}
print("===== 상품 주문 내역 =====")
for num, (name, price, quantity) in enumerate(zip(names, prices, quantities), start=1):
    print(f"""
{num}. {name}
가격: {price:,}원
수량: {quantity}개
주문 금액: {(price * quantity):,}원
""")
    orders[name]=price * quantity

print(f"""
===== 주문 결과 =====
전체 주문 수량: {sum(quantities)}개
총 주문 금액: {sum(orders.values()):,}원
최고 주문 금액 상품: {[x for x,y in orders.items() if y == max(orders.values())][0]}
최고 주문 금액: {max(orders.values()):,}원
""")