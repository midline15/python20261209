emails = [
    "  USER01@gmail.com  ",
    "user02@naver.com",
    "USER01@GMAIL.COM",
    "hello123",
    "  user03@daum.net ",
    "user04@naver.com",
    "test@",
    "USER02@NAVER.COM",
    "admin@gmail.com"
]
valid_emails=[]
for email in emails:
    email = email.strip().lower()
    sp = email.split("@")
    if len(sp) != 2:
        continue
    id = sp[0]
    domain = sp[1]
    if email.count("@") == 1 and id and domain and domain.count(".") == 1 :
        valid_emails.append(email)

complite_emails = sorted(set(valid_emails))
print("""
===== 유효한 이메일 목록 =====
""")
for i,email in enumerate(complite_emails,start=1):
    print(f"{i}. {email}")

print(f"""
===== 이메일 검사 결과 =====

전체 이메일: {len(emails)}개
잘못된 이메일: {len(emails)-len(valid_emails)}개
제거된 중복 이메일: {len(valid_emails)- len(complite_emails)}개
최종 유효한 이메일: {len(complite_emails)}개
""")
user_cnt = {}
for email in complite_emails:
    domain = email.split("@")[1]
    user_cnt[domain] = user_cnt.get(domain,0)+1
    
print("""
===== 도메인별 회원 수 =====
""")
for domain in sorted(user_cnt):
    print(f"{domain}: {user_cnt[domain]}명")