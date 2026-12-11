numbers = [1, 2, 3, 4, 5]
# 각 숫자를 두 배로 변환합니다.
print(list(map(lambda n: n * 2, numbers)))
# 짝수만 통과시킵니다.
print(list(filter(lambda n: n % 2 == 0, numbers)))

students = [{"name": "민수", "score": 80}, {"name": "유나", "score": 95}]
# 점수를 기준으로 내림차순 정렬합니다.
print(sorted(students, key=lambda student: student["score"], reverse=True))