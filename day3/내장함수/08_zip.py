names = ["민수", "지우", "유나"]
scores = [80, 90, 100]
# 같은 위치의 이름과 점수를 한 쌍으로 묶습니다.
for name, score in zip(names, scores):
    print(name, score)
# 번호를 1부터 시작하여 이름을 출력합니다.
for num, name in enumerate(names, start=1):
    print(num, name)

for (num, name), score in zip(enumerate(names, start=1), scores):
    print(num, name, score)


import itertools

names = ["철수", "영희", "민수", "지수"]
scores = [90, 85, 95]
for num, (name, score) in enumerate(itertools.zip_longest(names, scores, fillvalue="없음"), start=1):
    print(num, name, score)