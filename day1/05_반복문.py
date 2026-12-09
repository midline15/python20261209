# # i는 이번 반복에서 꺼낸 숫자를 저장하는 변수입니다.
# for i in range(5,1,-2):
#     # i가 0, 1, 2일 때 각각 한 번씩 실행합니다.
#     print("현재 i:", i)

# # 들여쓰기가 끝났으므로 반복문이 끝난 뒤 한 번만 실행합니다.
# print("반복 종료")

# # 문자열에서 문자를 하나씩 꺼냅니다.
# for ch in "Python":
#     print(ch)


# list = [1,3,2,9,8,5]
# sum = 0
# for num in list :
#     sum += num
# print(f"합 : {sum}, 평균 : {sum / len(list)}")

# max1 = list[0]
# for num in list :
#     max1 = num if num > max1 else max1

# print(max1)
# print(max(list))

# # 구구단
# for y in range(1,10) :
#     for x in range(2, 10) :
#         print(f"{x}*{y}={x*y}", end="\t")
#     print()


# 종료 명령을 받을 때까지 반복합니다.
while True:
    command = input("명령: ")
    if command == "종료":
        break
    print("입력한 명령:", command)
print("프로그램 종료")