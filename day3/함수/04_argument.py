def total(*args):
    # 전달받은 값들을 튜플로 모아 합계를 계산합니다.
    print(args)
    return sum(args)

print(total(1, 2, 3, 4))

def introduce(name, *hobbies):
    print(name)
    for hobby in hobbies:
        print(hobby,end="")

introduce("민수", "축구", "독서")