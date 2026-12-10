seats = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

print("==== 영화관 좌석 예약 =====")

while True : 
    print("좌석 번호: 1 2 3 4 5 6 7 8 9 10")
    print("좌석 상태:", end=" ")

    for seat in seats :
        if seat == 0 :
            print("O",end=" ")
        else :
            print("X", end=" ")
    print()

    seat_num = int(input("예약할 좌석 번호(종료: 0):"))
    if seat_num == 0 :
        print(f"""===== 프로그램 종료 =====
총 예약 좌석: {seats.count(1)}석
남은 좌석: {seats.count(0)}석

""")
        break
    elif seat_num < 1 or seat_num > len(seats) :
        print("잘못된 좌석 번호입니다.")
        continue
    elif seats[seat_num -1] == 1:
        print("이미 예약된 좌석입니다.")
        continue
    else :
        seats[seat_num -1] = 1
        print(f"{seat_num}번 좌석이 예약되었습니다.")

