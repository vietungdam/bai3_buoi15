available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def start_program():
    global available_seats, flight_revenue

    def is_valid_int(val_str):
        if val_str.isdigit():
            val = int(val_str)
            if val > 0:
                return True
        return False

    def calculate_ticket_price(quantity, ticket_class):
        """
        Tinh toan tong chi phi mua ve may bay dua tren so luong va hang ghe.
        
        Args:
            quantity (int): So luong ve dat mua.
            ticket_class (int): Hang ghe (1: Economy, 2: Business).
            
        Returns:
            float: Tong so tien phai thanh toan da bao gom phi dich vu.
        """
        if ticket_class == 1:
            price_per_seat = BASE_PRICE
            class_name = "Economy"
        else:
            price_per_seat = BASE_PRICE * 1.5
            class_name = "Business"
            
        subtotal = quantity * price_per_seat
        service_fee = subtotal * 0.05
        final_total = subtotal + service_fee
        
        print("-> Xác nhận đặt chỗ:")
        print(f"Số lượng: {quantity} | Hạng: {class_name}")
        print(f"Tạm tính: ${subtotal:.1f}")
        print(f"Phí dịch vụ (5%): ${service_fee:.1f}")
        print(f"Tổng thanh toán: ${final_total:.1f}")
        
        return final_total

    def handle_booking():
        print("--- ĐẶT VÉ MÁY BAY ---")
        qty_str = input("Nhập số lượng vé: ")
        if not is_valid_int(qty_str):
            print("Dữ liệu nhập vào không hợp lệ.")
            return
            
        class_str = input("Chọn hạng vé (1: Economy, 2: Business): ")
        if class_str != "1" and class_str != "2":
            print("Dữ liệu nhập vào không hợp lệ.")
            return
            
        quantity = int(qty_str)
        ticket_class = int(class_str)
        
        global available_seats, flight_revenue
        if quantity > available_seats:
            print(f"Rất tiếc, chuyến bay chỉ còn [{available_seats}] chỗ trống.")
            return
            
        final_total = calculate_ticket_price(quantity, ticket_class)
        available_seats -= quantity
        flight_revenue += final_total
        print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")

    def handle_cancel():
        print("--- HỦY VÉ & HOÀN TIỀN ---")
        qty_str = input("Nhập số lượng vé muốn hủy: ")
        if not is_valid_int(qty_str):
            print("Dữ liệu nhập vào không hợp lệ.")
            return
            
        quantity = int(qty_str)
        global available_seats, flight_revenue
        
        if available_seats + quantity > 50:
            print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
            return
            
        refund_amount = quantity * BASE_PRICE * 0.8
        available_seats += quantity
        flight_revenue -= refund_amount
        
        print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount:.1f} (80% giá cơ bản).")
        print(f"Ghế trống hiện tại: {available_seats}")

    def handle_status():
        """
        In bao cao tinh trang chi tiet cua chuyen bay hien tai VN2026.
        Bao gom thong tin suc chua, so ghe da dat, so ghe trong va doanh thu.
        """
        booked_seats = 50 - available_seats
        print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
        print("Sức chứa tối đa: 50")
        print(f"Ghế đã đặt: {booked_seats}")
        print(f"Ghế trống: {available_seats}")
        print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        match choice:
            case "1":
                handle_booking()
            case "2":
                handle_cancel()
            case "3":
                handle_status()
            case "4":
                print("Hệ thống đóng. Phiên làm việc kết thúc.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

start_program()