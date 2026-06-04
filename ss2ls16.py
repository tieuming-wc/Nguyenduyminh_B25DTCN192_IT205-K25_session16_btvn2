yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]
def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)

#lỗi tham chiếu
# tạo 1 bản sao là đc
# em tra mạng nha: Chuỗi là kiểu dữ liệu bất biến (immutable). Phương thức replace() tạo ra một chuỗi mới nhưng không lưu vào đâu cả. Bạn chỉ đang "đọc" kết quả của replace() rồi vứt bỏ nó, trong khi phần tử tại index 0 trong danh sách vẫn giữ nguyên giá trị cũ
#gán lại trả về từ replace vào đúng vị trí là đc
