"""
===================================================================
TÀI LIỆU THIẾT KẾ LỚP BISTROTABLE
===================================================================

1. Class Attributes (Thuộc tính Lớp):
   - _vat_rate | Ý nghĩa: Thuế suất VAT áp dụng chung cho toàn bộ nhà hàng.

2. Instance Attributes (Thuộc tính Đối tượng):
   - Quyền Public:
        + capacity | Sức chứa tối đa của bàn.

   - Quyền Private (Có dấu __):
        + __table_id | Mã định danh của bàn ăn.
        + __current_bill | Tổng tiền tạm tính hiện tại của bàn.

3. Methods (Các Phương thức):

   - Hàm khởi tạo __init__(self, table_id, capacity):
        + Khởi tạo mã bàn, sức chứa.
        + Hóa đơn ban đầu bằng 0.

   - Getters (@property):
        + table_id:
            Trả về mã bàn.
        + current_bill:
            Trả về tiền tạm tính hiện tại.
        + status:
            Tính toán động trạng thái bàn.
            Nếu current_bill == 0 -> Đang trống.
            Nếu current_bill > 0 -> Có khách.
        + total_payment:
            Tính tổng tiền thanh toán gồm VAT.

   - Instance Methods:
        + order_dish(amount):
            Tăng tiền hóa đơn.
        + cancel_dish(amount):
            Giảm tiền hóa đơn.
        + checkout():
            Thanh toán và reset hóa đơn về 0.

   - Class Methods:
        + update_vat_rate(cls, new_rate):
            Cập nhật VAT toàn hệ thống.

   - Static Methods:
        + validate_table_id(table_id):
            Kiểm tra mã bàn hợp lệ.
            Phải bắt đầu bằng TB và có ít nhất 3 ký tự.
===================================================================
"""


class BistroTable:
    _vat_rate = 0.08

    def __init__(self, table_id, capacity):
        self.__table_id = table_id
        self.capacity = capacity
        self.__current_bill = 0

    @property
    def table_id(self):
        return self.__table_id

    @property
    def current_bill(self):
        return self.__current_bill

    @property
    def status(self):
        if self.__current_bill == 0:
            return "Đang trống"
        return "Có khách"

    @property
    def total_payment(self):
        return int(
            self.__current_bill *
            (1 + BistroTable._vat_rate)
        )

    def order_dish(self, amount):
        self.__current_bill += amount

    def cancel_dish(self, amount):
        if amount > self.__current_bill:
            print(
                "Lỗi: Số tiền giảm trừ vượt quá "
                "giá trị hóa đơn hiện tại!"
            )
            return False

        self.__current_bill -= amount
        return True

    def checkout(self):
        total = self.total_payment
        self.__current_bill = 0
        return total

    @classmethod
    def update_vat_rate(cls, new_rate):
        cls._vat_rate = new_rate

    @staticmethod
    def validate_table_id(table_id):
        return (
            table_id.startswith("TB")
            and len(table_id) >= 3
        )


table_records = [
    BistroTable("TB01", 4),
    BistroTable("TB02", 2),
    BistroTable("TB03", 8)
]


def find_table(table_id):
    for table in table_records:
        if table.table_id == table_id:
            return table
    return None


def display_tables():
    print("\n--- SƠ ĐỒ BÀN ĂN RIKKEI BISTRO ---")

    for index, table in enumerate(table_records, start=1):
        print(
            f"{index}. Mã bàn: {table.table_id} | "
            f"Sức chứa: {table.capacity} người | "
            f"Tạm tính: {table.current_bill:,}đ | "
            f"Trạng thái: {table.status}"
        )

    print("----------------------------------")


def main():
    while True:
        print("\n===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN - RIKKEI BISTRO =====")
        print("1. Hiển thị sơ đồ & Trạng thái bàn ăn")
        print("2. Gọi món mới (Tăng tiền hóa đơn)")
        print("3. Hủy món / Giảm trừ hóa đơn")
        print("4. Cập nhật thuế suất VAT toàn nhà hàng")
        print("5. Thanh toán hóa đơn & Trả bàn trống")
        print("6. Thoát chương trình")
        print("=====================================================")

        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case "1":
                display_tables()

            case "2":
                print("\n--- GỌI MÓN MỚI ---")

                table_id = input(
                    "Nhập mã bàn gọi món: "
                ).upper()

                if not BistroTable.validate_table_id(table_id):
                    print("Mã bàn không hợp lệ!")
                    continue

                table = find_table(table_id)

                if not table:
                    print("Không tìm thấy bàn!")
                    continue

                try:
                    amount = int(
                        input(
                            "Nhập giá tiền món ăn mới: "
                        )
                    )

                    if amount <= 0:
                        print(
                            "Vui lòng nhập số tiền "
                            "là một số nguyên dương!"
                        )
                        continue

                    table.order_dish(amount)

                    print(
                        f">> Thành công: Đã ghi nhận "
                        f"món ăn {amount:,}đ vào "
                        f"Bàn '{table.table_id}'."
                    )

                    print(
                        f">> Số tiền tạm tính hiện tại "
                        f"của bàn: "
                        f"{table.current_bill:,}đ."
                    )

                except ValueError:
                    print(
                        "Vui lòng nhập số tiền "
                        "là một số nguyên dương!"
                    )

            case "3":
                print(
                    "\n--- HỦY MÓN / GIẢM TRỪ HÓA ĐƠN ---"
                )

                table_id = input(
                    "Nhập mã bàn cần hủy món: "
                ).upper()

                if not BistroTable.validate_table_id(table_id):
                    print("Mã bàn không hợp lệ!")
                    continue

                table = find_table(table_id)

                if not table:
                    print("Không tìm thấy bàn!")
                    continue

                try:
                    amount = int(
                        input(
                            "Nhập giá trị món muốn giảm trừ: "
                        )
                    )

                    if amount <= 0:
                        print(
                            "Vui lòng nhập số tiền "
                            "là một số nguyên dương!"
                        )
                        continue

                    if table.cancel_dish(amount):
                        print(
                            f">> Thành công: Đã giảm trừ "
                            f"{amount:,}đ khỏi "
                            f"Bàn '{table.table_id}' "
                            f"do sự cố bếp."
                        )

                        print(
                            f">> Số tiền tạm tính còn lại: "
                            f"{table.current_bill:,}đ."
                        )

                        if table.current_bill == 0:
                            print(
                                f">> Bàn '{table.table_id}' "
                                f"hiện đã chuyển về trạng thái "
                                f"Đang trống."
                            )

                except ValueError:
                    print(
                        "Vui lòng nhập số tiền "
                        "là một số nguyên dương!"
                    )

            case "4":
                print(
                    "\n--- CẬP NHẬT THUẾ SUẤT VAT "
                    "TOÀN NHÀ HÀNG ---"
                )

                print(
                    f"[HỆ THỐNG] Thuế suất VAT "
                    f"hiện tại là: "
                    f"{BistroTable._vat_rate * 100:.0f}% "
                    f"({BistroTable._vat_rate})"
                )

                try:
                    new_rate = float(
                        input(
                            "Nhập thuế suất VAT mới "
                            "(ví dụ: 0.1 cho 10%): "
                        )
                    )

                    if not (0 <= new_rate <= 0.2):
                        print(
                            "Tỷ lệ thuế không hợp lệ!"
                        )
                        continue

                    BistroTable.update_vat_rate(
                        new_rate
                    )

                    print(
                        f"\n>> Thông báo: "
                        f"Rikkei Bistro cập nhật "
                        f"thuế suất VAT mới ở mức "
                        f"{new_rate * 100:.0f}% "
                        f"thành công!"
                    )

                except ValueError:
                    print(
                        "Tỷ lệ thuế không hợp lệ!"
                    )

            case "5":
                print(
                    "\n--- THANH TOÁN HÓA ĐƠN ---"
                )

                table_id = input(
                    "Nhập mã bàn thanh toán: "
                ).upper()

                if not BistroTable.validate_table_id(table_id):
                    print("Mã bàn không hợp lệ!")
                    continue

                table = find_table(table_id)

                if not table:
                    print("Không tìm thấy bàn!")
                    continue

                if table.current_bill == 0:
                    print(
                        "Lỗi: Bàn này hiện đang trống, "
                        "không có hóa đơn để thanh toán!"
                    )
                    continue

                print(
                    f"\n--- HÓA ĐƠN THANH TOÁN "
                    f"BÀN {table.table_id} ---"
                )

                print(
                    f"Số tiền món ăn: "
                    f"{table.current_bill:,}đ"
                )

                print(
                    f"Thuế suất VAT áp dụng: "
                    f"{BistroTable._vat_rate * 100:.0f}%"
                )

                print(
                    f"Tổng tiền cần thanh toán "
                    f"(gồm thuế): "
                    f"{table.total_payment:,}đ"
                )

                print("-----------------------------------")

                table.checkout()

                print(
                    f">> Thanh toán thành công! "
                    f"Bàn '{table.table_id}' "
                    f"đã được dọn sạch và chuyển "
                    f"sang trạng thái Đang trống."
                )

            case "6":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống "
                    "điều phối bàn ăn Rikkei Bistro!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()