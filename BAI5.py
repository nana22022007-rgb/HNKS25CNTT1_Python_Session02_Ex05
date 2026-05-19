name = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Nhập tuổi: "))
spo2 = int(input("Nhập nồng độ oxy trong máu (SpO2 %): "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "))
insurance = input("Có thẻ Bảo hiểm Y tế không? (yes/no): ").lower()

if spo2 < 90 or heart_rate > 120:
    triage = "BÁO ĐỘNG ĐỎ (Cấp cứu khẩn)"
elif 90 <= spo2 <= 95 or 100 <= heart_rate <= 120:
    triage = "BÁO ĐỘNG VÀNG (Theo dõi sát)"
else:
    triage = "XANH (Khám thường)"

if age < 6 or age >= 80:
    fee = 0
elif insurance == "yes":
    fee = 250000
else:
    fee = 500000

print("\n--- KẾT QUẢ PHIẾU KHÁM ---")
print(f"Bệnh nhân: {name}")
print(f"Tuổi: {age}")
print(f"Phân luồng: {triage}")
print(f"Tạm ứng viện phí: {fee} VNĐ")