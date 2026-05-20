print("--- phần mềm tính tổng quỹ lương ---")
total_budget =0
for employee_number in range(1,4):
    print("đang xử lý nhân viên số",employee_number)
    salary = int(input("nhập mứ lương(vnđ):"))
    total_budget =total_budget+salary
    print("=> kết quả : tổng quan ngân sách cần chuẩn bị là : ",total_budget,"vnđ")
'''
Dò luồng thực thi của chương trình : 
+khởi tạo biến ngân sách ban đầu 
+tạo vòng lặp nhập số nhân viên cần nhận lương
+cho nhập số lương nhân viên
+tổng số lương nhân viên dể ngân sách chuẩn bị
+ in ra màn hình 
Giải thích rõ tại sao biến total_budget không cộng dồn được mà chỉ giữ lại: bơi biến
total_budget đặt trong vòng for khiến mỗi lần vòng lặp đều sẽ bị đặt lại về 0
Chỉ ra lỗi logic kinh điển liên quan đến vòng lặp và gán giá trị: đặt biến ban đầu trong vòng lặp. 
'''
