# Hệ thống quản lý hóa đơn Rikkei Coffee

class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    # Thêm món vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Property chỉ đọc
    @property
    def total_amount(self):
        return self.__total_amount

    # Tính hóa đơn sau VAT
    def calculate_final_bill(self):
        return self.__total_amount + (
            self.__total_amount * CoffeeOrder.vat_rate
        )

    # Class Method cập nhật VAT toàn hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate


# ----------------------------
# KIỂM THỬ HỆ THỐNG
# ----------------------------

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

# Nhân viên cố gắng sửa tiền hóa đơn
order_table1.total_amount = 0

# Cập nhật VAT toàn hệ thống
CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền Bàn 1: {order_table1.total_amount} VNĐ")
print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")

print(f"Thuế VAT Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT Bàn 2: {order_table2.vat_rate}")

# 1 Việc gán trực tiếp order_table1.total_amount = 0 vi phạm tính Đóng gói (Encapsulation) trong OOP.
# 2 Để kích hoạt Name Mangling, đổi total_amount thành:
# __total_amount
# 3 Để cho phép đọc nhưng không cho phép sửa tổng tiền, sử dụng Decorator:
# @property
# 4 Dòng self.vat_rate = new_rate tạo một Instance Attribute mới cho đối tượng hiện tại, không thay đổi Class Attribute vat_rate của lớp.
# 5 Để cập nhật VAT cho toàn bộ hệ thống, sử dụng:
# @classmethod

# và thay tham số self bằng:

# cls