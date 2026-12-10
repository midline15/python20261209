lockers = {101: "민수", 102: "", 103: "지영", 104: ""}

while True:
    input_num = int(input("사물함 번호(종료: 0):"))
    if input_num == 0 :
        empty = 0
        for locker,user in lockers.items() :
            if not user :
                user = "비어있음 "
                empty += 1
            print(f"{locker}번: {user}")
        print(f"빈 사물함: {empty}개")
        break
    elif input_num not in lockers.keys():
        print("존재하지 않는 사물함입니다.")
    elif not lockers[input_num]:
        input_name = input("이용자 이름:")
        lockers[input_num]= input_name
    elif lockers[input_num] :
        print(f"현재 이용자: {lockers[input_num]}")
        if input("반납하시겠습니까? (y/n):") == "y" :
            lockers[input_num] = ""
            print(f"{input_num}번 사물함 반납 완료")
         