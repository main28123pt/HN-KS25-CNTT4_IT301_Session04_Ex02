"""Chương trình CLI tiết kiệm tích lũy Techcombank. Chạy: python main.py"""

from tiet_kiem import (
    MAX_MONTHS,
    balance_after,
    money,
    months_to_reach,
    parse_money,
    parse_rate,
    yearly_table,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    raw = input(prompt).strip()
    if not raw.isdigit():
        raise ValueError(message)
    value = int(raw)
    if value < low or value > high:
        raise ValueError(message)
    return value


def format_rate(rate_bp):
    """Định dạng điểm cơ bản thành %/năm, ví dụ 650 -> 6.50."""
    return f"{rate_bp / 100:.2f}"


def input_account():
    """Chức năng 1: nhập tiền gửi và lãi suất, trả về (principal, rate_bp)."""
    raw_money = input("Tiền gửi (đồng): ")
    try:
        principal = parse_money(raw_money)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return None

    raw_rate = input("Lãi suất (%/năm): ")
    try:
        rate_bp = parse_rate(raw_rate)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return None

    print(f"Đã lưu: gửi {money(principal)}, lãi {format_rate(rate_bp)}%/năm.")
    return principal, rate_bp


def handle_balance_after(account):
    """Chức năng 2: tính số dư sau n tháng (1..600)."""
    if account is None:
        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
        return
    principal, rate_bp = account
    try:
        months = read_count(
            "Số tháng: ",
            1,
            MAX_MONTHS,
            "Số tháng phải là số nguyên từ 1 đến 600",
        )
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    result = balance_after(principal, rate_bp, months)
    print(f"Sau {months} tháng: {money(result)}")


def handle_months_to_reach(account):
    """Chức năng 3: tính số tháng đạt mục tiêu."""
    if account is None:
        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
        return
    principal, rate_bp = account
    raw_target = input("Số tiền mục tiêu (đồng): ")
    try:
        target = parse_money(raw_target)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    try:
        k = months_to_reach(principal, rate_bp, target)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    print(f"Cần {k} tháng để đạt {money(target)}.")


def handle_yearly_table(account):
    """Chức năng 4: in bảng số dư cuối mỗi năm (1..50 năm)."""
    if account is None:
        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
        return
    principal, rate_bp = account
    try:
        years = read_count(
            "Số năm: ",
            1,
            50,
            "Số năm phải là số nguyên từ 1 đến 50",
        )
    except ValueError as err:
        print(f"Lỗi: {err}")
        return

    table = yearly_table(principal, rate_bp, years)
    for idx, bal in enumerate(table, start=1):
        print(f"Năm {idx}: {money(bal)}")


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    account = None
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            updated = input_account()
            if updated is not None:
                account = updated
        elif choice == "2":
            handle_balance_after(account)
        elif choice == "3":
            handle_months_to_reach(account)
        elif choice == "4":
            handle_yearly_table(account)
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()