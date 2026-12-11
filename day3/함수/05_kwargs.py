def show_info(**kwargs):
    print(kwargs, type(kwargs))
    # 이름과 값을 딕셔너리로 받아 하나씩 출력합니다.
    for key, value in kwargs.items():
        print(key, value)

show_info(name="유나", age=20, city="인천")

# 기본 매개변수, 가변 위치 인자, 키워드 전용 인자 순서입니다.
def order(name, count=1, *extras, delivery=False, **options):
    print(name, count, extras, delivery, options)

order("커피", 2, "샷 추가", delivery=True, size="L")