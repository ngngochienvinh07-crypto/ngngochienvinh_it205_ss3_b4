# 1. PHÂN TÍCH INPUT / OUTPUT
# Input:
# - HR nhập số lượng nhân sự mới trong tháng.
# - Dữ liệu nhập từ bàn phím bằng hàm input().
# - Sau đó ép kiểu sang int để xử lý số nguyên.
# Điều kiện hợp lệ:
# - Phải là số nguyên lớn hơn 0.
# Output:
# - Nếu nhập sai:
#     -> Hiển thị thông báo lỗi.
#     -> Yêu cầu nhập lại.
# - Nếu nhập đúng:
#     -> Hiển thị thông báo ghi nhận thành công.
#     -> Kết thúc chương trình.
# 2. PHÂN TÍCH EDGE CASES
# Edge Case 1: Nhập số 0
# - Không hợp lệ.
# - Vì nghiệp vụ yêu cầu:
#   nếu không có nhân sự mới thì không sử dụng hệ thống này.
# Edge Case 2: Nhập số âm
# - Không hợp lệ.
# - Vì số lượng nhân sự không thể là số âm.
# 3. PHÂN TÍCH GIẢI PHÁP VÒNG LẶP
# Giải pháp sử dụng:
# - while True kết hợp break

# Cơ chế hoạt động:
# - while True tạo vòng lặp vô hạn.
# - Hệ thống liên tục yêu cầu nhập dữ liệu.
# - Nếu dữ liệu không hợp lệ:
#       -> In thông báo lỗi.
#       -> Quay lại đầu vòng lặp để nhập tiếp.
# - Nếu dữ liệu hợp lệ:
#       -> In thông báo thành công.
#       -> Dùng break để thoát vòng lặp.
# 4. ĐÁNH GIÁ GIẢI PHÁP
# Ưu điểm:
# - Code ngắn gọn.
# - Dễ kiểm soát điều kiện dừng.
# - Phù hợp cho validation loop.
# Nhược điểm:
# - Người mới học có thể khó hiểu vì dùng vòng lặp vô hạn.

while True:
    number_of_employees = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if number_of_employees > 0:
        print(f"Đã ghi nhận yêu cầu cấp phát tài sản cho {number_of_employees} nhân sự mới")
        exit()
    print("Lỗi: Số lượng không hợp lệ! Vui lòng nhập 1 con số lớn hơn 0")
