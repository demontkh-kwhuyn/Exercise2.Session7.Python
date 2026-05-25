transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
# transaction.strip()
# parts = transaction.split("-")
# student_name = parts[0].title()
# course_code = parts [1]
# amount = parts [2]
# status = parts[3].upper()

# print( "Học viên:", student_name)
# print( "Khóa học:", course_code)
# print("So tiên:", amount, "VND")
# print("Trạng thái:", status)

'''
vì transaction.strip() Không được gán lại 
Chuỗi giao dịch gốc có cấu trúc dạng: Tên học viên | Mã khóa học | Số tiền | Trạng thái. Như vậy, ký tự phân tách chính xác là dấu gạch đứng |.
Việc sử dụng transaction.split("-") là sai hoàn toàn vì dấu gạch ngang - chỉ là một ký tự nằm bên trong mã khóa học (ví dụ: PYTHON-01). 
    Nếu tách bằng dấu -, chuỗi sẽ bị cắt sai vị trí, phá vỡ cấu trúc dữ liệu cần lấy.
Khi tách bằng dấu -, hệ thống sẽ chia chuỗi thành 2 phần: phần trước dấu - ("  nguyEN vAn a | PYTHON") và phần sau dấu - ("01 | 15000000 | paid  ").
    Điều này khiến danh sách parts thu được bị sai lệch hoàn toàn về cả số lượng phần tử lẫn nội dung của từng trường thông tin (tên, mã môn, số tiền, trạng thái bị dính chùm vào nhau).
Kể cả khi chúng ta tách đúng bằng dấu |, các khoảng trắng thừa ở hai đầu của mỗi phân đoạn dữ liệu (ví dụ: "  nguyEN vAn a ", " PYTHON-01 ") vẫn sẽ tồn tại. Việc .strip() lại từng phần tử sau khi tách giúp loại bỏ triệt để các khoảng trắng thừa này trước khi đưa vào các hàm xử lý tiếp theo như .title() hay .upper().
Khi vừa được cắt ra từ chuỗi gốc, amount vẫn đang ở dạng chuỗi văn bản ("15000000"). Python không hỗ trợ định dạng phân tách hàng nghìn (format số) trên kiểu dữ liệu chuỗi. Chúng ta bắt buộc phải ép kiểu nó sang số nguyên int() hoặc số thực float() thì mới áp dụng được cú pháp định dạng tiền tệ.
'''
# sửa lỗi 
transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()

course_code = parts[1].strip()

amount_str = parts[2].strip()

status = parts[3].strip().upper()

amount_number = int(amount_str) 

formatted_amount = f"{amount_number:,} VND"

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", formatted_amount)
print("Trạng thái:", status)