cart = []
while True :
    input_num = input("1.추가 2.삭제 3.조회 0.종료 : ").strip()
    if input_num == "1":
        prod = input("상품명: ")
        cart.append(prod)
    elif input_num == "2":
        target = input("삭제할 상품: ")
        if target in cart:
            cart.remove(target)
        else :
            print("없는 상품입니다.")
    elif input_num == "3":
        print(cart)
    elif input_num == "0":
        print(f"최종 장바구니: {cart}")
        break