scores = [80, 95, 70]
print(abs(-7))
print(round(3.14159, 2))
print(min(scores), max(scores))
print(sum(scores))
print(sorted(scores, reverse=True))
# sorted는 문자열도 글자 단위로 정렬한 리스트를 반환합니다.
print(sorted("cab"))
print("".join(sorted("cab")))
# round(2.5)는 2, round(3.5)는 4입니다. 
# 정확히 중간이면 짝수 쪽으로 반올림하며 실수 표현 오차도 영향을 줄 수 있습니다. 
# 금액 계산에는 별도의 정확한 십진수 처리가 필요할 수 있습니다.