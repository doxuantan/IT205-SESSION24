# Câu 1

# Nếu để points là thuộc tính public, người dùng có thể gán giá trị sai như số âm hoặc chuỗi, làm mất tính toàn vẹn dữ liệu và gây lỗi cho các phép tính cộng/trừ điểm sau này.

# Câu 2

# Để tạo bộ lọc kiểm tra dữ liệu trước khi gán giá trị mới cho __points, sử dụng:

# @points.setter
# Câu 3

# Hàm is_eligible_for_voucher() không sử dụng bất kỳ thuộc tính nào của đối tượng (self), nên việc truyền self là dư thừa và làm thiết kế kém hợp lý.

# Câu 4

# Để gọi trực tiếp bằng:

# MemberCard.is_eligible_for_voucher(250000)

# ta sử dụng:

# @staticmethod

# Khác với @classmethod:

# @staticmethod: không nhận self và không nhận cls.
# @classmethod: nhận tham số cls để thao tác với Class Attribute.


class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# ---------------------
# KỊCH BẢN KIỂM THỬ
# ---------------------

card1 = MemberCard("Le Van C", 100)

# Thử gán điểm không hợp lệ
card1.points = -50

print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")

# Gọi trực tiếp từ Class
result = MemberCard.is_eligible_for_voucher(250000)

print(f"Hóa đơn 250000 có được tặng Voucher không? {result}")