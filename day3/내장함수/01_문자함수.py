# # 특정 문자 집합을 양쪽 끝에서 제거할 수도 있습니다.
# print("***공지***".strip("*"))
# # 단어 하나를 제거하는 것이 아니라 양쪽 끝의 a, b, c 문자를 반복적으로 제거합니다
# text = "aabccbcHelloabcbaabcbc"
# print(text.strip("abc"))
# # 접두사와 접미사가 정확히 일치할 때만 제거합니다.
# print("ID-100".removeprefix("ID-"))
# print("report.txt".removesuffix(".txt"))


# # 시작문자 확인
# code = "VIP-100"
# print(code.startswith("VIP-"))
# # 확장자를 소문자로 통일한 뒤 확인합니다.
# filename = "photo.JPG"
# if filename.lower().endswith(".jpg"):
#     print("JPG 이미지입니다.")
# # 여러 확장자 중 하나인지 튜플로 검사할 수 있습니다. 리스트나 셋은 안됨.
# print(filename.lower().endswith((".jpg", ".png")))

# text = "사과 사과 바나나"
# # 모든 사과를 포도로 바꿉니다.
# print(text.replace("사과", "포도"))
# # 사과를 한번만 바꿉니다.
# print(text.replace("사과", "포도", 1))
# # 원래 값은 그대로입니다.
# print(text)
# # 전화번호의 하이픈을 제거합니다.
# phone = "010-1234-5678"
# print(phone.replace("-", ""))

# # 공백이 여러 개 있어도 기본 split은 단어만 꺼냅니다.
# print("  red   blue  ".split(" "))
# # 쉼표가 연속되면 빈 문자열도 결과에 들어갑니다.
# print("a,,b".split(","))
# # 최대 한 번만 나눕니다.
# print("a:b:c".split(":", 1))
