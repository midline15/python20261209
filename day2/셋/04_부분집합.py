required = {"read", "write"}
user_permissions = {"read", "write", "delete"}
# print(required <= user_permissions) # 부분집합
# print(user_permissions >= required) # 상위집합
# print(required.isdisjoint({"admin"})) # 공통 원소가 없는지
# 리스트의 중복을 제거합니다.
values = [9,8,7,3, 1, 3, 2, 1]
print(sorted(set(values))) # 정렬된 중복 없는 리스트
print(list(set(values))) # 정렬된 중복 없는 리스트
