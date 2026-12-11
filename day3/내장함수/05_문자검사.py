# 특수문자 숫자도 True
print("12③".isdigit())
# 10진숫자만 True
print("123".isdecimal())

print("-123".isdigit())
print("12.5".isdigit())


# print("한글".isalpha())
# print("abc123".isalnum())
# print("   ".isspace())
# print("".isdigit())