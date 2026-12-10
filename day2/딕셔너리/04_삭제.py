student = {"name": "민수", "age": 20, "score": 90}
removed = student.pop("age") # 삭제한 값을 따로 보관
# print(removed, student)
removed = student.pop("phone", "없음")
print(removed) # 없는 키도 안전하게 처리

del student["score"] # 리턴 없음
print(student)
student.clear() # 전체 삭제
print(student)