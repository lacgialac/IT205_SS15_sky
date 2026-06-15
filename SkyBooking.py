available_seats = 50
flight_revenue = 0.0

BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(ticket_quantity, seat_class):

    if seat_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = ticket_quantity * ticket_price
    service_fee = subtotal * 0.05

    return subtotal + service_fee


def book_ticket(ticket_quantity, total_cost):

    global available_seats
    global flight_revenue

    if ticket_quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn "
            f"{available_seats} chỗ trống."
        )
        return False

    available_seats -= ticket_quantity
    flight_revenue += total_cost

    return True


def refund_ticket(ticket_quantity):

    global available_seats
    global flight_revenue

    if available_seats + ticket_quantity > MAX_SEATS:
        return -1

    refund_amount = ticket_quantity * BASE_PRICE * 0.8

    available_seats += ticket_quantity
    flight_revenue -= refund_amount

    return refund_amount


def display_flight_status():


    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.2f}")


while True:

    width = 45

    print("\n")
    print("=" * width)
    print("SKYBOOKING SYSTEM".center(width))
    print("=" * width)
    print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
    print("1. Đặt vé máy bay")
    print("2. Hủy vé & Hoàn tiền")
    print("3. Xem tình trạng chuyến bay")
    print("4. Đóng hệ thống")
    print("=" * width)

    choice = input("Chọn chức năng (1-4): ")

    if choice not in ["1", "2", "3", "4"]:
        print("Vui lòng chọn từ 1 đến 4.")
        continue

    if choice == "1":

        print("\n--- ĐẶT VÉ MÁY BAY ---")

        ticket_quantity = int(input("Nhập số lượng vé: "))

        if ticket_quantity <= 0:
            print("Số lượng vé không hợp lệ.")
            continue

        seat_class = int(
            input("Chọn hạng vé (1: Economy, 2: Business): ")
        )

        if seat_class not in [1, 2]:
            print("Hạng vé không hợp lệ.")
            continue

        if ticket_quantity > available_seats:
            print(
                f"Rất tiếc, chuyến bay chỉ còn "
                f"{available_seats} chỗ trống."
            )
            continue

        if seat_class == 1:
            seat_name = "Economy"
            ticket_price = BASE_PRICE
        else:
            seat_name = "Business"
            ticket_price = BASE_PRICE * 1.5

        subtotal = ticket_quantity * ticket_price
        service_fee = subtotal * 0.05

        total_cost = calculate_ticket_cost(
            ticket_quantity,
            seat_class
        )

        print("-> Xác nhận đặt chỗ:")
        print(
            f"Số lượng: {ticket_quantity} | "
            f"Hạng: {seat_name}"
        )
        print(f"Tạm tính: ${subtotal}")
        print(f"Phí dịch vụ (5%): ${service_fee}")
        print(f"Tổng thanh toán: ${total_cost}")

        if book_ticket(ticket_quantity, total_cost):
            print(
                f"Đặt vé thành công! "
                f"Ghế trống còn lại: {available_seats}"
            )

    elif choice == "2":

        print("\n--- HỦY VÉ & HOÀN TIỀN ---")

        ticket_quantity = int(
            input("Nhập số lượng vé muốn hủy: ")
        )

        if ticket_quantity <= 0:
            print("Số lượng vé không hợp lệ.")
            continue

        refund_amount = refund_ticket(ticket_quantity)

        if refund_amount == -1:
            print(
                "Lỗi: Số lượng vé hủy vượt quá "
                "số vé đã bán ra."
            )
        else:
            print(
                f"Hủy vé thành công. "
                f"Hệ thống đã hoàn lại: "
                f"${refund_amount:.2f}"
            )
            print(
                f"Ghế trống hiện tại: "
                f"{available_seats}"
            )

    elif choice == "3":
        display_flight_status()

    elif choice == "4":
        print("Cảm ơn bạn đã sử dụng SKYBOOKING SYSTEM.")
        break