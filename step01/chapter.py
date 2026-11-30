join_months = 8
leave_days = join_months 
print(leave_days)    

#확장 — 출장 규정(식비 30,000원, 숙박비 100,000원)으로 
# 2박 3일 출장의 최대 출장비를 계산한다. (식비는 3일, 숙박비는 2박)

meal_cost = 30000*3
lodging_cost = 100000*2

total_cost = meal_cost+lodging_cost
print(f"2박 3일 출장의 최대 출장비는 {total_cost}입니다")

#도전 — 대화 10번에 매번 입력 800 토큰, 출력 300 토큰을 썼다. 
# 입력 단가는 1,000 토큰당 0.15, 
# 출력 단가는 0.6일 때 총비용을 round()로 소수점 둘째 자리까지 반올림해 출력한다.

input_token = 800
output_token = 300
total_token = 10*((input_token / 1000 * 0.15) + (output_token / 1000 * 0.6))
print(round(total_token,2))