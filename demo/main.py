# import logging
# logging.basicConfig(
#     level = logging.INFO,
#     filename = 'logging_info.log',
#     filemode = 'a',
#     format = '%(asctime)s - %(levelname)s %(message)s',
#     datefmt = '%y:%m:%d: %H:%M%S'
# )

# # class 
# class Phone:
#     # phương thức khởi tạo đóng vai trò như 1 người gác cổng
#     # self đại diện cho một đối tượng hiện tại đang gọi phương thức vd: phone
#     # branch, model, color chính là thuộc tính hay còn gọi là atribute
#     def __init__(self, brand, model, color):
#         self.brand = brand
#         self.model = model
#         self.color = color
#         self.pin = 100 
#         # mặc định ban đầu pin là 100%


#         # khai báo phương thức để xử lý logic
#     def use_phone(self, minutes):
#             self.pin -= minutes * 0.5
#             print(f'Đã sử dụng điện thoại trong {minutes} Pin còn lại là: {self.pin}')



# # instance: khơi tạo thực thể điện thoại
# # của tôi và của mẹ
# my_phone = Phone("APPLE", 'IP17 PRX', "WHITE")
# mom_phone = Phone("OPPO", 'ÓP1S', 'Pink')

# # xem thông tin bằng cách gọi thuộc tính của đối tượng
# print(f'Điện thoại của tôi là: {my_phone.brand} Tên" {my_phone.model} Màu:{my_phone.color}')
# print(f'Dung lượng pin của tôi: {my_phone.pin}')


# # # tạo 1 lớp cơ bản và in lỗi nếu thiếu tham số
# # False_aa = Phone('AA')
# # print(False_aa)
# my_phone.pin = 85
# # Kiểm chứng về tính độc lập dữ liệu
# print(f'Pin của tôi: {my_phone.pin}')
# print(f'Pin của mẹ tôi: {mom_phone.pin}') 


# my_phone.use_phone(30)

# ==================================================

# method là hàm được định nghĩa bên trong 1 lớp
# class bank:
#     # Khơi tạo sd ban đầu
#     def __init__(self, balance ):
#         self.balance = balance

#     # phương thức nạp tiền
#     def add_balance(self, amount):
#         self.balance += amount
#         print(f'Nạp tiền thành công số dư hiện tại là {self.balance}')

#     # rút tiền kèm kiểm tra điều kiện
#     def withraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print(f'Rút tiền thành công số dư còn lại: {self.balance}')
#         else:
#             print('Số dư không đủ!')


# # tạo đối tượng tk
# my_acount = bank(10000)
# # gọi phương thức nạp tiền
# my_acount.add_balance(5000)

# ===============================================================================================

# static methods: là 1 phương thức thuộc về lớp class không găn với bất kì đối tượng cụ thể nào
# class myclass:
#     @staticmethod
#     def caculator( agr1, arg2 ):
#         return agr1 + arg2




# # ví dụ minh họa static
# class mathoperater:
#     @staticmethod
#     def add(a, b):
#      return a + b
#     @staticmethod
#     def is_even(number):
#        return number % 2 == 0        
    
# # gọi trực tiếp qua tên class không cần khởi tạo đối tượng
# result = mathoperater.add(5, 10)
# check = mathoperater.is_even(2)

# print(f'Kết quả là: {result}')
# print(f"Đây là số chăn: {check}")
# sử dụng khi làm 1 nhiệm vụ độc lập 
# xaay dựng ra tiện ích vd kiểm tra định dạng email chuyern tiền



# =============================================================

# TÍNH ĐÓNG GÓI 
# class demo:
#     def __init__(self):
#         self.public_var = 'Ai cũng truy cập được'
#         self._proceted_var = 'chỉ áp dụng trong nội bộ của class'
#         self.__public_var = 'cấm truy cập trực tiếp'

# class employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.__base__salary = salary

# nhanvien = employee('Tân', 50000000)
# class acount:
#     def __init__(self, balance):
#         self.__balance = balance

#     @property
#     def balance(self):
#         return self.__balance
    

#     @balance.setter
#     def balance(self, value):
#         if value < 0:
#             raise ValueError('Số dư không được âm!')
#         else:
#             self.__balance = value

# # khởi tạo đối tượnh
# acc = acount(100000)
# # truy cập vào balance
# print(f'{acc.balance}')


# # cập nhật giá trị cho balance
# acc.balance = 100
# print(f'{acc.balance}')

class PTITStudent:
    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa


    def say_hi(self, class_name):
        print(f"Tôi là {self.name}, chào anh em {class_name} nhé!")


    def xeploai(self):
        if self.gpa > 3.6:
            return "Xuất sắc"
        elif self.gpa > 3.2:
            return 'Giỏi'
        elif self.gpa > 3.0:
            return 'Khá'
        else:
            return 'trung bình' 

student_rikkei = PTITStudent("Long", 4.0)
student_tuxa = PTITStudent("Tan", 3.7)
student_chinhquy = PTITStudent("Dang", 3.8)

# print(student_rikkei.name, student_rikkei.gpa)

student_rikkei.say_hi("CNTT7")
student_tuxa.say_hi("CNTT1")
student_chinhquy.say_hi("TX01")

print(f'Xếp loại gpa của rikkei: {student_rikkei.xeploai()}')