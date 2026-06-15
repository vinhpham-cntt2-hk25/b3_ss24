class MemberCard:
    # Thuộc tính lớp (Class Attribute) - Áp dụng toàn hệ thống
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()  # Tự động viết hoa chữ cái đầu của tên
        self.__points = 0         # Thuộc tính đóng gói (Private)
        self.__tier = "Standard"  # Thuộc tính đóng gói (Private)

    # Getter cho thuộc tính __points (Chỉ đọc từ bên ngoài)
    @property
    def points(self):
        return self.__points

    # Getter cho thuộc tính __tier (Chỉ đọc từ bên ngoài)
    @property
    def tier(self):
        return self.__tier

    # Static Method: Kiểm tra định dạng mã thẻ trước khi khởi tạo
    @staticmethod
    def is_valid_card_id(card_id):
        if not isinstance(card_id, str):
            return False
        # Mã thẻ phải có độ dài bằng 4, bắt đầu bằng "RC" và 2 ký tự sau phải là số
        if len(card_id) == 4 and card_id.startswith("RC") and card_id[2:].isdigit():
            return True
        return False

    # Class Method: Cập nhật tỷ giá điểm cho toàn bộ hệ thống
    @classmethod
    def update_point_value(cls, new_value):
        if isinstance(new_value, int) and new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    # Instance Method: Tích điểm khi khách mua hàng
    def earn_points(self, bill_amount):
        if bill_amount < 0:
            return 0, False
        
        points_earned = bill_amount // 10000
        if points_earned > 0:
            self.__points += points_earned
            # Kiểm tra điều kiện thăng hạng tự động
            if self.__points >= 100 and self.__tier == "Standard":
                self.__tier = "VIP"
                return points_earned, True  # Trả về số điểm tích và trạng thái thăng hạng
        return points_earned, False

    # Instance Method: Tiêu điểm đổi ưu đãi
    def redeem_points(self, points_to_use):
        # Bẫy dữ liệu: Điểm sử dụng phải lớn hơn 0 và không vượt quá điểm hiện có
        if points_to_use <= 0 or points_to_use > self.__points:
            return -1  # Mã lỗi quy định giao dịch thất bại
        
        self.__points -= points_to_use
        discount_amount = points_to_use * self.point_value_vnd
        return discount_amount


# --- CHƯƠNG TRÌNH CHÍNH (MAIN FLOW) ---
def main():
    # Cơ sở dữ liệu danh sách đối tượng thẻ thành viên
    cards_database = [
        MemberCard("RC01", "Nguyen Van A"),
        MemberCard("RC02", "Tran Thi B")
    ]
    # Thiết lập sẵn dữ liệu mẫu ban đầu để dễ kiểm test chức năng
    cards_database[0].earn_points(1500000) # RC01 có 150 điểm (Hạng VIP)
    cards_database[1].earn_points(200000)  # RC02 có 20 điểm (Hạng Standard)

    while True:
        print("\n===== HE THONG THE THANH VIEN RIKKEI COFFEE =====")
        print("1. Xem danh sach the thanh vien")
        print("2. Dang ky the moi")
        print("3. Khach mua hang (Tich diem)")
        print("4. Khach dung diem (Doi uu dai)")
        print("5. Cap nhat ty gia quy doi diem (He thong)")
        print("6. Thoat chuong doan")
        print("==================================================")
        
        choice = input("Chon chuc nang (1-6): ").strip()

        if choice == "1":
            print("\n--- DANH SACH THE THANH VIEN ---")
            if not cards_database:
                print("He thong chua co the thanh vien nao.")
            else:
                for idx, card in enumerate(cards_database, 1):
                    # Truy cập points và tier an toàn thông qua @property getter
                    print(f"{idx}. Ma: {card.card_id} | Ten: {card.name:<20} | Diem: {card.points:<4} | Hang: {card.tier}")

        elif choice == "2":
            print("\n--- DANG KY THE THANH VIEN MOI ---")
            card_id = input("Nhap ma the: ").strip()

            # Bẫy dữ liệu 2: Kiểm tra tính hợp lệ của định dạng mã thẻ qua Static Method
            if not MemberCard.is_valid_card_id(card_id):
                print("Dinh dang ma the khong hop le! (Phai co dang RCxx, vi du: RC01, RC99)")
                continue

            # Kiểm tra mã thẻ đã tồn tại trong danh sách database chưa
            is_duplicate = any(card.card_id == card_id for card in cards_database)
            if is_duplicate:
                print("Ma the da ton tai trong he thong! Vui long kiem tra lai.")
                continue

            name = input("Nhap ten khach hang: ").strip()
            if not name:
                print("Ten khach hang khong duoc de trong!")
                continue

            # Thỏa mãn mọi điều kiện -> Tiến hành khởi tạo đối tượng mới
            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)
            print("\nDang ky the thanh vien thanh cong!")
            print(f"Ma the: {new_card.card_id}")
            print(f"Ten khach hang: {new_card.name}")
            print(f"Diem ban dau: {new_card.points}")
            print(f"Hang the: {new_card.tier}")

        elif choice == "3":
            print("\n--- KHACH MUA HANG - TICH DIEM ---")
            card_id = input("Nhap ma the: ").strip()
            
            # Tìm kiếm đối tượng thẻ trong database
            target_card = next((card for card in cards_database if card.card_id == card_id), None)
            if not target_card:
                print("Khong tim thay ma the nay trong he thong!")
                continue

            try:
                bill_amount = int(input("Nhap tong tien hoa don: ").strip())
                if bill_amount <= 0:
                    print("So tien hoa don phai lon hon 0 VNĐ!")
                    continue
            except ValueError:
                print("Vui long nhap so nguyen hop le cho tong tien hoa don!")
                continue

            # Gọi hàm nghiệp vụ tích điểm của đối tượng tương ứng
            points_earned, is_upgraded = target_card.earn_points(bill_amount)
            
            print(f"\nKhach hang: {target_card.name}")
            print(f"Hoa don: {bill_amount:,} VND")
            print(f"So diem duoc tich: {points_earned}")
            print(f"Tong diem hien tai: {target_card.points}")
            
            if is_upgraded:
                print("\nChuc mung! Khach hang da duoc nang hang len VIP.")
            print(f"Hang the hien tai: {target_card.tier}")

        elif choice == "4":
            print("\n--- KHACH DUNG DIEM - DOI UU DAI ---")
            print(f"Ty gia hien tai: 1 diem = {MemberCard.point_value_vnd:,} VND")
            card_id = input("Nhap ma the: ").strip()

            target_card = next((card for card in cards_database if card.card_id == card_id), None)
            if not target_card:
                print("Khong tim thay ma the nay trong he thong!")
                continue

            try:
                points_to_use = int(input("Nhap so diem muon su dung: ").strip())
            except ValueError:
                print("Vui long nhap so nguyen cho so diem muon su dung!")
                continue

            # Gọi hàm nghiệp vụ tiêu điểm
            result = target_card.redeem_points(points_to_use)

            # Bẫy dữ liệu 3: Kiểm tra xử lý trường hợp trừ âm điểm hoặc điểm không hợp lệ
            if result == -1:
                print("\nKhong the doi diem!")
                print("So diem muon su dung vuot qua so diem hien co hoac khong hop le.")
                print(f"Diem hien tai cua khach: {target_card.points}")
                print("Diem cu duoc giu nguyen.")
                print(f"So diem sau giao dich: {target_card.points}")
            else:
                print(f"\nDa tru {points_to_use} diem.")
                print(f"Khach hang duoc giam gia {result:,} VND vao hoa don!")
                print(f"So diem con lai: {target_card.points}")
                print(f"Hang the hien tai: {target_card.tier}")

        elif choice == "5":
            print("\n--- CAP NHAT TY GIA QUY DOI DIEM ---")
            print(f"Ty gia hien tai: 1 diem = {MemberCard.point_value_vnd:,} VND")
            
            try:
                new_value = int(input("Nhap ty gia moi cho 1 diem: ").strip())
            except ValueError:
                print("Vui long nhap so nguyen hop le!")
                continue

            # Gọi Class Method để cập nhật dữ liệu chung cấp lớp
            if MemberCard.update_point_value(new_value):
                print("\nCap nhat ty gia thanh cong!")
                print(f"Ty gia moi: 1 diem = {MemberCard.point_value_vnd:,} VND")
            else:
                print("Gia tri nhap vao khong hop le (Phai la so nguyen duong)!")

        elif choice == "6":
            print("\nCam on ban da su dung he thong the thanh vien Rikkei Coffee!")
            break
        else:
            print("Chuc nang lua chon khong hop le! Vui long chon tu 1 den 6.")

if __name__ == "__main__":
    main()