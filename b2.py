
# (1) Phân tích lỗi
# Dò luồng thực thi (Trace code) khi working_days = 0:
# Vòng lặp for bắt đầu với employee_number = 1.
# Người dùng nhập working_days = 0.
# Biểu thức if working_days == 0: trả về True.
# Hệ thống chạy vào trong nhánh if, in ra dòng chữ "CẢNH BAO: Nhân viên nghi ca thang...".
# Sau khi kết thúc khối if, chương trình tiếp tục chạy tuần tự xuống dòng bonus_amount = working_days * 200000.
# Hệ thống tính ra bonus_amount = 0 và in ra thông báo đã gửi Email thưởng 0 VNĐ.
# 
# Lý do hệ thống vẫn tiếp tục chạy:
# Nhánh if hiện tại chỉ bao bọc duy nhất một câu lệnh print cảnh báo. Nó không hề có lệnh điều hướng vòng lặp. Theo nguyên lý thực thi tuần tự của Python, sau khi chạy xong khối lệnh con của if, chương trình sẽ tự động nhảy xuống các dòng code tiếp theo ngay phía dưới.
# 
# Vấn đề cấu trúc điều kiện trong vòng lặp:
# Khối logic tính thưởng và gửi email đang đặt ở ngoài (ngang hàng với if), biến nó thành đoạn code luôn luôn chạy trong mỗi vòng lặp mà không phụ thuộc vào điều kiện của ngày công.

# Sửa code
print (" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT --- ")

# Vòng lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân vien số", employee_number, " -- ")

# Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))

# Kiểm tra diều kiện
    if working_days == 0:
        print ("CẢNH BAO: Nhân viên nghi ca thang. Khong xet duyet thưong.")
    else:

        bonus_amount = working_days * 200000
        print("-> Đã gui Email: Chúc mừng nhan dược", bonus_amount, "VNĐ tien thưởng!")
    print("--------------------------------------------------------\n")

print ("Đã hoàn tất quá trình duyệt thường cho 3 nhân viên!")