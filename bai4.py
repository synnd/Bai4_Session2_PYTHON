# INPUT
# age : 	    Tuổi bệnh nhân	    int
# systolic_bp: 	Huyết áp tâm thu	int
# blood_sugar:  Đường huyết	        int

# Điều kiện kiểm tra
# Tuổi < 75, > 0
# Huyết áp từ 90 → 140
# Đường huyết < 150, > 0

# OUTPUT 
# Bệnh nhân bắt buộc phải thỏa mãn TẤT CẢ các điều kiện trên mới được in ra kết quả: "ĐỦ ĐIỀU KIỆN PHẪU THUẬT". Nếu trượt bất kỳ tiêu chí nào, hệ thống phải báo "TỪ CHỐI PHẪU THUẬT".

# Giai pháp 1 -- Gộp điều kiện
# Kiểm tra các điều kiện trong 1 câu if gồm tuổi, đường huyết, huyết áp
# Ưu điểm
# Code ngắn gọn, dễ viết
# Nhược điểm
# Không biết bệnh nhân trượt điều kiện nào.
# Khó mở rộng khi nghiệp vụ phức tạp hơn.

# Giai pháp 2 -- Diều kiện lồng nhau
# Kiểm tra từng điều kiện :  tuổi => huyết áp => đường huyết
# Ưu điểm
# Có thể thông báo lỗi chi tiết từng điều kiện.
# Logic kiểm tra rõ ràng theo từng bước.

# Nhược điểm
# Code dài hơn.
# Nếu lồng quá sâu sẽ khó đọc.

# ==> Chọn giải pháp 2 vì trong thực tế cần biết chính xác lí do từ chối là gì
# bệnh viện cần xác nhận lí do đó để xử lí


age = int(input("Nhập tuổi bệnh nhân: "))
systolic_bp = int(input("Nhập huyết áp: "))
blood_sugar = int(input("Nhập đường huyết: "))

if age < 0 or systolic_bp < 0 or blood_sugar<0 :
    print("Dữ liệu nhập vào phải lơn hơn 0")
else :
    if age > 75 :
        print("Từ chối phẫu thuật : Bệnh nhân quá tuổi")
    else :
        if not (90< systolic_bp < 140):
            print("Từ chối phậu thuật: Huyết áp không nằm trong mức an toàn")
        else : 
            if blood_sugar >= 150 :
                print("Từ chối phẫu thuật :  Đường huyết vượt mức cho phép.")
            else : 
                print("Đủ điều kiện phẫu thuật")    