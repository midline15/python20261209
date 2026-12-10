steps = [4500, 8200, 6100, 10500, 7500, 12000, 3800]
print(f"""
===== 일주일 걸음 수 분석 =====
총 걸음 수: {sum(steps)}보
평균 걸음 수: {sum(steps)/len(steps):.1f}보
최대 걸음 수: {max(steps)}보
최소 걸음 수: {min(steps)}보
목표 달성 일수: {sum(1 for x in steps if x >= 8000)}일""")