stations = ("서울", "광명", "천안아산", "대전", "동대구", "부산")
print("출발역:",stations[0])
print("도착역:",stations[-1])
print("전체 역:",len(stations))
print("중간 정차역:", stations[2:5])
input_station = input("역 이름 입력: ")
index=0
for i,station in enumerate(stations) :
    if station == input_station:
        index = i+1
        break
print(f"{station}은 {index}번째 역입니다.")