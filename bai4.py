# Triển khai code

print("===== HỆ THỐNG TIẾP NHẬN SINH HIỆU =====")
ma_benh_nhan = input("Nhập mã bệnh nhân: ")

nhiet_do = float(input("Nhập nhiệt độ cơ thể: "))
nhip_tim = int(input("Nhập nhịp tim: "))

print("\n===================================")
print("      THÔNG TIN SINH HIỆU")
print("===================================")

print("Mã bệnh nhân :", ma_benh_nhan)
print("Nhiệt độ     :", nhiet_do)
print("Nhịp tim     :", nhip_tim)

print("===================================")
print("KIỂM TRA KIỂU DỮ LIỆU")
print("===================================")

print(type(nhiet_do))
print(type(nhip_tim))