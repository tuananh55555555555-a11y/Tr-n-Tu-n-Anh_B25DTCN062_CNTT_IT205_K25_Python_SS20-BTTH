import logging

logging.basicConfig(
    filename='arena_tickets.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A",
        "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B",
        "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C",
        "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]


def calculate_total_revenue(tickets):
    total = 0.0
    for ticket in tickets:
        if "status" not in ticket or "price" not in ticket:
            raise KeyError("price or status")
        if ticket["status"] == "Booked":
            total += float(ticket["price"])
    return total


def display_tickets(tickets):
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<6} | {'Tên Khách Hàng':<16} | {'Giá Vé':<7} | {'Chỗ Ngồi':<8} | Trạng Thái")
    print("-" * 65)

    try:
        for ticket in tickets:
            ticket_id = ticket["ticket_id"]
            buyer_name = ticket["buyer_name"]
            price = ticket["price"]
            status = ticket["status"]
            seat = ticket["seat"]

            seat_str = f"{seat[0]}-{seat[1]}"
            status_str = f"Cancelled [ĐÃ HỦY]" if status == "Cancelled" else status

            print(
                f"{ticket_id:<6} | {buyer_name:<16} | {price:<7.1f} | {seat_str:<8} | {status_str}")

        print("-" * 65)
        logging.info("User viewed ticket list.")
    except KeyError as e:
        print(f"Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
        print("-" * 65)
        logging.error(f"Missing key while displaying ticket: {e}")


def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")
    while True:
        ticket_id = input("Nhập mã vé: ").strip().upper()

        is_exist = False
        for ticket in tickets:
            if ticket.get("ticket_id") == ticket_id:
                is_exist = True
                break

        if is_exist:
            print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return
        break

    buyer_name = input("Nhập tên khách hàng: ").strip()

    while True:
        try:
            price_input = input("Nhập giá vé: ").strip()
            price = float(price_input)
            if price <= 0:
                print("\nGiá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nGiá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    zone = input("Nhập khu vực ghế: ").strip()

    while True:
        try:
            seat_num = int(input("Nhập số ghế: ").strip())
            break
        except ValueError:
            print("\nSố ghế phải là số nguyên. Vui lòng nhập lại.")

    # Tạo tuple cho seat và thêm dictionary mới vào list
    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (zone, seat_num)
    }
    tickets.append(new_ticket)
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()

    target_ticket = None
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            target_ticket = ticket
            break

    if not target_ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return

    new_zone = input("Nhập khu vực ghế mới: ").strip()

    while True:
        try:
            new_seat_num = int(input("Nhập số ghế mới: ").strip())
            break
        except ValueError:
            print("\nSố ghế phải là số nguyên. Vui lòng nhập lại.")

    target_ticket["seat"] = (new_zone, new_seat_num)
    print(
        f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_zone}-{new_seat_num}.")
    logging.info(
        f"Seat changed for ticket {ticket_id} to {new_zone}-{new_seat_num}")


def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()

    target_ticket = None
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            target_ticket = ticket
            break

    if not target_ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return

    if target_ticket["status"] == "Cancelled":
        print(f"\nVé {ticket_id} đã ở trạng thái Cancelled trước đó.")
        return

    target_ticket["status"] = "Cancelled"
    print(f"\nThành công: Vé {ticket_id} đã được hủy.")
    logging.warning(f"Ticket {ticket_id} has been cancelled.")


def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")
    booked_count = 0
    cancelled_count = 0
    for ticket in tickets:
        if ticket.get("status") == "Booked":
            booked_count += 1
        elif ticket.get("status") == "Cancelled":
            cancelled_count += 1

    try:
        total_revenue = calculate_total_revenue(tickets)
        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {total_revenue:,}")
        logging.info(f"Revenue report generated. Total: {total_revenue}")
    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")
        logging.error(f"Missing key while calculating revenue: {e}")


def main():
    """
    Hàm điều khiển menu chính của hệ thống.
    """
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("========================================")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            display_tickets(ticket_db)

        elif choice == "2":
            book_ticket(ticket_db)

        elif choice == "3":
            change_seat(ticket_db)

        elif choice == "4":
            cancel_ticket(ticket_db)

        elif choice == "5":
            calculate_revenue(ticket_db)

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
            logging.info("Ticket management system closed.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6!")
            logging.warning("Invalid menu choice selected")

if __name__ == "__main__":
    main()