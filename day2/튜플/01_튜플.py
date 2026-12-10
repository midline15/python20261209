# x 좌표와 y 좌표를 하나의 묶음으로 저장합니다.
point = (10, 20)
print(point)
print(point[0])  # 첫 번째 좌표
print(point[-1]) # 마지막 좌표
print(len(point)) # 항목 개수
# point[0] = 20 -> 수정 불가능

num1 = (100) # 그냥 숫자임
num2 = (100,) # 튜플임
num3 = 100, 200 # 튜플임
print(type(num3))