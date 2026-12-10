balances = {"민수": 3000, "지영": 1000, "수빈": 5000}
fares = (("버스", 1500), ("지하철", 1400), ("마을버스", 1200))
rides = [("민수", "버스"), ("지영", "지하철"),
         ("수빈", "마을버스"), ("민수", "지하철"),
         ("현우", "버스"), ("수빈", "택시")]

success = 0
total = 0
for name, ride in rides :
    print(f"{name} / {ride}: ", end="")
    fee = 0
    list=[]
    for fare in  fares:
        if ride == fare[0]:
            fee = fare[1]
            list.append(ride)
            break

    if name not in balances.keys():
        print("미등록 카드")
    elif not(ride in list):
        print("이용 불가")
    elif balances[name] < fee :
        print("잔액 부족")
    else:
        success +=1
        total += fee
        balances[name] -= fee
        print(f"이용 완료 (잔액 {balances[name]}원)")

print(f"""
성공한 이용: {success}건
총 차감 금액: {total}원""")
for name, balance in balances.items() :
    print(f"{name}: {balance}원")
