required = {"텐트", "침낭", "랜턴", "물", "의자"}
packed = {"텐트", "랜턴", "물", "카메라"}

while True:
    print(f"""챙긴 필수 준비물 : {required & packed}
빠진 준비물: {required-packed}
추가 준비물: {packed-required}""")

    packed.add(input("새로 챙긴 물건:"))
    print(f"""남은 준비물: {required-packed}
남은 준비물 개수: {len(required-packed)}""")
    if len(required-packed) :
        print("준비물이 부족합니다.")
    else:
        print("출발 준비 완료")
        break
