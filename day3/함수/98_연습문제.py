# 도서명과 대출 가능한 수량
books = {
    "파이썬": 3,
    "자바": 2,
    "데이터베이스": 1,
    "HTML": 0
}
# 회원 이름, 도서명, 대출 신청 수량
requests = [
    ("민수", "파이썬", 2),
    ("지영", "자바", 1),
    ("수빈", "파이썬", 2),
    ("현우", "HTML", 1),
    ("지민", "데이터베이스", 1),
    ("유진", "리액트", 1),
    ("서준", "자바", 1)
]

def check_available(books, book, amount):
    if book not in books :
        return False, "대출 실패 (존재하지 않는 도서)"
    elif books[book] == 0:
        return False, "대출 실패 (남은 도서 없음)"
    elif books[book] < amount:
        return False, "대출 실패 (수량 부족)"
    else :
        return True, "대출 성공"

def borrow_book(books, book, amount=1):
    books[book] -= amount

print("""
===== 도서 대출 처리 결과 =====
""")
success = 0
borrow_books=0
for name, book, amount in requests:
    is_avilable, message = check_available(books, book, amount)
    print(f"{name} / {book} {amount}권: {message}")
    if is_avilable:
        borrow_book(books, book, amount)
        success += 1
        borrow_books += amount

print(f"""
===== 대출 결과 집계 =====

전체 대출 신청: {len(requests)}건
대출 성공: {success}건
대출 실패: {len(requests) - success}건
총 대출 도서: {borrow_books}권

===== 남은 도서 현황 =====
""")

for book, amount in books.items():
    print(f"{book}: {amount}권", end=" ")
    if amount == 0:
        print("(대출 불가)")
    else:
        print()