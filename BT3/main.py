# Câu 1

# point_value_vnd được đặt là Class Attribute vì đây là quy định chung áp dụng cho tất cả thẻ thành viên. 
# Nếu khai báo trong __init__ bằng self.point_value_vnd thì mỗi thẻ sẽ có một tỷ giá riêng. Khi cập nhật tỷ giá ở chức năng 5, phải sửa từng đối tượng thay vì chỉ sửa một lần cho toàn hệ thống.

# Câu 2

# is_valid_card_id() nên dùng @staticmethod vì hàm này chỉ kiểm tra định dạng mã thẻ, 
# không sử dụng dữ liệu của đối tượng (self) hay lớp (cls). Không cần tạo object trước khi kiểm tra, có thể gọi trực tiếp:

# MemberCard.is_valid_card_id("RC01")
# Câu 3

# Tính đóng gói thông qua __points giúp ngăn người dùng hoặc nhân viên tự ý sửa điểm tích lũy từ bên ngoài như:

# card.points = 1000

# Điểm chỉ được thay đổi thông qua các phương thức nghiệp vụ earn_points() và redeem_points(), 
# giúp bảo vệ dữ liệu và tránh gian lận.



class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    def earn_points(self, bill_amount):
        earned_points = bill_amount // 10000
        self.__points += earned_points

        if self.__points >= 100:
            self.__tier = "VIP"

        return earned_points

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0

        if points_to_use > self.__points:
            return False, 0

        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd

        return True, discount

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) != 4:
            return False

        if not card_id.startswith("RC"):
            return False

        if not card_id[2:].isdigit():
            return False

        return True


cards_database = []

card1 = MemberCard("RC01", "Nguyen Van A")
card1.earn_points(1500000)

card2 = MemberCard("RC02", "Tran Thi B")
card2.earn_points(200000)

cards_database.append(card1)
cards_database.append(card2)

while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("6. Thoát chương trình")

    choice = input("Chọn chức năng (1-6): ")

    match choice:

        case "1":
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")

            if len(cards_database) == 0:
                print("Chưa có thẻ thành viên.")
            else:
                for i, card in enumerate(cards_database, start=1):
                    print(
                        f"{i}. Mã: {card.card_id} | "
                        f"Tên: {card.name} | "
                        f"Điểm: {card.points} | "
                        f"Hạng: {card.tier}"
                    )

        case "2":
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

            card_id = input("Nhập mã thẻ: ").upper()

            if not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ!")
                continue

            is_exist = False

            for card in cards_database:
                if card.card_id == card_id:
                    is_exist = True
                    break

            if is_exist:
                print("Mã thẻ đã tồn tại trong hệ thống!")
                continue

            name = input("Nhập tên khách hàng: ")

            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)

            print("\nĐăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")

        case "3":
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

            card_id = input("Nhập mã thẻ: ")

            found_card = None

            for card in cards_database:
                if card.card_id == card_id:
                    found_card = card
                    break

            if found_card is None:
                print("Không tìm thấy thẻ!")
                continue

            bill_amount = int(input("Nhập tổng tiền hóa đơn: "))

            earned = found_card.earn_points(bill_amount)

            print(f"\nKhách hàng: {found_card.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {earned}")
            print(f"Tổng điểm hiện tại: {found_card.points}")

            if found_card.tier == "VIP":
                print("Hạng thẻ hiện tại: VIP")
            else:
                print("Hạng thẻ hiện tại: Standard")

        case "4":
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

            card_id = input("Nhập mã thẻ: ")

            found_card = None

            for card in cards_database:
                if card.card_id == card_id:
                    found_card = card
                    break

            if found_card is None:
                print("Không tìm thấy thẻ!")
                continue

            points_to_use = int(input("Nhập số điểm muốn sử dụng: "))

            success, discount = found_card.redeem_points(points_to_use)

            if success:
                print(f"\nĐã trừ {points_to_use} điểm.")
                print(
                    f"Khách hàng được giảm giá "
                    f"{discount:,} VNĐ vào hóa đơn!"
                )
                print(f"Số điểm còn lại: {found_card.points}")
                print(f"Hạng thẻ hiện tại: {found_card.tier}")

            else:
                print("\nKhông thể đổi điểm!")
                print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
                print(f"Điểm hiện tại của khách: {found_card.points}")
                print(
                    f"Số điểm sau giao dịch: {found_card.points}"
                )

        case "5":
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")

            print(
                f"Tỷ giá hiện tại: "
                f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
            )

            new_value = int(
                input("Nhập tỷ giá mới cho 1 điểm: ")
            )

            MemberCard.update_point_value(new_value)

            print("\nCập nhật tỷ giá thành công!")
            print(
                f"Tỷ giá mới: "
                f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
            )

        case "6":
            print(
                "\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!"
            )
            break

        case _:
            print("Lựa chọn không hợp lệ!")