scores = {"국어": 90, "영어": 80, "수학": 100}
# 키만 순회합니다.
for subject in scores:
    print(subject)
# 값만 순회하여 합계를 구합니다.
total = 0
for score in scores.values():
    total += score
print("합계:", total)
# 키와 값을 동시에 꺼냅니다.
for subject, score in scores.items():
    print(f"{subject}: {score}점")
print("평균:", total / len(scores))