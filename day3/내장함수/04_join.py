words = ["Python", "is", "fun"]
# 단어 세 개를 공백으로 연결합니다.
print(" ".join(words))
# 슬래시를 사이에 넣어 연결합니다.
print("/".join(["2026", "12", "04"]))
# 빈 문자열을 구분자로 사용하면 바로 붙습니다.
print("".join(["a", "b", "c"]))
# 정수는 먼저 문자열로 바꿉니다.
numbers = [10, 20, 30]
texts = [str(n) for n in numbers]
print(", ".join(texts))