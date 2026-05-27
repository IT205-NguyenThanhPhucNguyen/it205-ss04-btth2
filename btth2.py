total_revenue = 0
count_day = 0

for i in range(1, 8):
    revenue = int(input(f"Nhập doanh thu ngày {i}: "))

    total_revenue += revenue

    if revenue >= 5000000:
        count_day += 1

avg_revenue = total_revenue / 7

print("Báo cáo doanh thu tuần Rikkei Store")
print(f"Tổng doanh thu cả tuần: {total_revenue}")
print(f"Doanh thu trung bình mỗi ngày: {avg_revenue}")
print(f"Số ngày đạt doanh thu mục tiêu: {count_day}")