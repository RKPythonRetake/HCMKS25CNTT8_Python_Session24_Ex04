import re
import sys


class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id: str, item_name: str, base_price: float):
        self.item_id = item_id.strip().upper()
        self.item_name = " ".join(item_name.strip().split()).title()
        self.__base_price = 0.0
        self.__is_available = True
        self.base_price = base_price

    @property
    def is_available(self) -> bool:
        return self.__is_available

    @property
    def base_price(self) -> float:
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price: float) -> None:
        if new_price > 0:
            self.__base_price = new_price
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    def toggle_availability(self) -> None:
        self.__is_available = not self.__is_available

    def calculate_final_price(self) -> float:
        return self.__base_price + (self.__base_price * MenuItem.service_charge)

    @classmethod
    def update_service_charge(cls, new_rate: float) -> None:
        cls.service_charge = new_rate

    @staticmethod
    def is_valid_item_id(item_code: str) -> bool:
        return bool(re.match(r"^[A-Z]{2}\d{2}$", item_code))


def find_menu_item(item_id: str, database: list) -> MenuItem:
    clean_id = item_id.strip().upper()
    for item in database:
        if item.item_id == clean_id:
            return item
    return None


def display_menu() -> None:
    print("===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình")
    print("======================================================")


menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]

while True:
    display_menu()
    try:
        choice = int(input("Chọn chức năng (1-6): ").strip())
    except ValueError:
        print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 6.")
        continue

    if choice == 1:
        print("--- THỰC ĐƠN RIKKEI COFFEE ---")
        for index, item in enumerate(menu_db, start=1):
            status_text = "Đang bán" if item.is_available else "Hết hàng"
            final_price = item.calculate_final_price()
            print(f"{index}. Mã: {item.item_id:<4} | Tên: {item.item_name:<16} | "
                  f"Trạng thái: {status_text:<9} | Giá niêm yết: {final_price:,.0f} VNĐ")

    elif choice == 2:
        print("--- THÊM MÓN MỚI VÀO MENU ---")
        item_id = input("Nhập mã món: ").strip()

        if not MenuItem.is_valid_item_id(item_id):
            print("Mã món không hợp lệ!")
            print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
            continue

        if find_menu_item(item_id, menu_db):
            print("Mã món này đã tồn tại trong danh sách thực đơn!")
            continue

        item_name = input("Nhập tên món: ")
        try:
            base_price = float(input("Nhập giá gốc: "))
            if base_price <= 0:
                print("Giá gốc khởi tạo phải lớn hơn 0!")
                continue
        except ValueError:
            print("Vui lòng nhập số tiền hợp lệ!")
            continue

        new_item = MenuItem(item_id, item_name, base_price)
        menu_db.append(new_item)
        print("Thêm món mới thành công!")

    elif choice == 3:
        print("--- CẬP NHẬT TRẠNG THÁI MÓN ---")
        item_id = input("Nhập mã món cần cập nhật: ")
        item = find_menu_item(item_id, menu_db)

        if not item:
            print("Không tìm thấy món ăn có mã này trong thực đơn!")
            continue

        item.toggle_availability()
        status_text = "ĐANG BÁN!" if item.is_available else "HẾT HÀNG!"
        print(f">> Đã cập nhật {item.item_name} thành {status_text}")

    elif choice == 4:
        print("--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
        item_id = input("Nhập mã món cần đổi giá: ")
        item = find_menu_item(item_id, menu_db)

        if not item:
            print("Không tìm thấy món ăn có mã này trong thực đơn!")
            continue

        try:
            new_price = float(input("Nhập giá tiền mới: "))
        except ValueError:
            print("Vui lòng nhập số tiền hợp lệ!")
            continue

        item.base_price = new_price
        if new_price > 0:
            print("Cập nhật giá gốc thành công!")

    elif choice == 5:
        print("--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
        current_percentage = MenuItem.service_charge * 100
        print(f"Phụ phí hiện tại: {current_percentage:.0f}%")
        try:
            new_rate = float(input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: "))
            if new_rate < 0:
                print("Mức phụ phí dịch vụ không được nhỏ hơn 0%!")
                continue
        except ValueError:
            print("Vui lòng nhập một số thập phân hợp lệ!")
            continue

        MenuItem.update_service_charge(new_rate)
        print("Cập nhật phụ phí dịch vụ thành công!")

    elif choice == 6:
        print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
        sys.exit(0)
    else:
        print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 6.")