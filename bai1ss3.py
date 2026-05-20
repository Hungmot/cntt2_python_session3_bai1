total_budget = 0
for i in range(1, 4):
    salary = int(input(f"Nhập lương nhân viên {i}: "))
    total_budget += salary
print(f"Tổng ngân sách cần chuẩn bị: {total_budget} VNĐ")
