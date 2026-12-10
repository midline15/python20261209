tags = {"Python", "Java"}
tags.add("Python") # 이미 있으므로 변화 없음
tags.update(["SQL", "HTML"])
# print(tags)
# print(sorted(tags))
tags.remove("Java") # 있는 원소만 삭제
tags.discard("CSS") # 없어도 오류 없음
print(sorted(tags))
print("SQL" in tags)
tags.clear()
print(tags)