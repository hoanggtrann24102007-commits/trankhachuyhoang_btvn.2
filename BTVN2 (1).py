total_revenue = 0
x = 0
for day in range(1,8):
    revenue = int(input(f"Nhập doanh thu ngày {day + 1}:    "))
    total_revenue += revenue
    if(revenue >= 5000000):
        x+=1
    avg_revenue = total_revenue / 7
print("Báo cáo doanh thu tuần Rikkei Store")
print(f"Tổng doanh thu cả tuần: {total_revenue} VNĐ")
print(f"Doanh thu trung bình mỗi ngày: {avg_revenue} VNĐ")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5.000.000 VNĐ): {x} ngày")