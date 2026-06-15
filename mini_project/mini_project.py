import logging
logging.basicConfig(
    level=logging.DEBUG, # Nhìn thấy toàn bộ luồng điều tra từ mức DEBUG trở lên
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

devices = [

    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},

    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}

]

def show_devices(devices_list):
    if len(devices_list) == 0:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        print("--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---")
        print(f"{'Mã TB':<6} | {'VỊ TRÍ PHÂN':<20} | {'CHỈ SỐ CŨ':<10} | {'CHỈ SỐ MỚI':<10} | {'TRẠNG THÁI'}")
        print("--------------------------------------------------------------------------")

        for device in devices_list:
            print(f"{device['id']:<6} | {device['location']:<20} | {device['old_index']:<10} | {device['new_index']:<10} | {device['status']}")
        print("--------------------------------------------------------------------------")

def update_indices(devices_list):
    if len(devices_list) == 0:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        while True:
            search_id = input("Nhập mã thiết bị cần cập nhật: ").strip().upper()
            check =None

            if search_id == "":
                print("Mã thiết bị không được để trống")
                continue

            for device in devices_list:
                if search_id == device['id']:
                    check = device
                    break
            
            if check is None:
                print('Mã thiết bị này không tồn tại trong danh sách hệ thống!')
                continue
            break

        while True:
            try:
                old_index = float(input("Nhập chỉ số cũ: "))

                if old_index < 0:
                    print("Chỉ số cũ phải là số thực hoặc số nguyên và lớn hơn hoặc bằng 0")
                    logging.error("[Lỗi]: Kỹ thuật viên nhập sai định dạng số tại ô chỉ số điện")
                    continue
                break
            except ValueError:
                print("Chỉ số phải là số thực hoặc số nguyên!")
                logging.error("[Lỗi]: Kỹ thuật viên nhập sai định dạng số tại ô chỉ số điện")
                continue

        while True:
            try:
                new_index = float(input("Nhập chỉ số mới: "))

                if new_index < old_index:
                    print("Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                    logging.error("[Lỗi]: chỉ số mới nhỏ hơn chỉ số cũ")
                    continue
                break
            except ValueError:
                print("Chỉ số phải là số thực hoặc số nguyên!")
                logging.error("[Lỗi]: Kỹ thuật viên nhập sai định dạng số tại ô chỉ số điện")
                continue

        check['old_index'] = old_index
        check['new_index'] = new_index

        print("Cập nhật thành công")
        logging.info(f"[Thành công]: Đã check-in số liệu cho thiết bị {search_id}")

def trigger_overload_alert(devices_list):
    if len(devices_list) == 0:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        while True:
            search_id = input("Nhập mã thiết bị cần cập nhật: ").strip().upper()
            check =None

            if search_id == "":
                print("Mã thiết bị không được để trống")
                continue

            for device in devices_list:
                if search_id == device['id']:
                    check = device
                    break
            
            if check is None:
                print('Mã thiết bị này không tồn tại trong danh sách hệ thống!')
                continue
            break

        if check['status'] == "Overload":
            print("Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
            return

        consumption_level = check['new_index'] - check['old_index']

        if consumption_level > 5000:
            check['status'] = "Overload"

            logging.warning(f"[Cảnh báo]: Thiết bị {search_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")

            print(f"[Thành công]: Thiết bị {search_id} đã được chuyển sang trạng thái OVERLOAD")
        else:
            print("Thiết bị chưa vượt ngưỡng tiêu thụ 5000 kWh")

def calculate_energy_financials(devices_list):
    if len(devices_list) == 0:
       return 0.0, 0.0, 0.0

    total_electricity = 0

    for device in devices_list:
        total_electricity += device['new_index'] - device['old_index']

    default_price = 3000

    total_price = total_electricity * default_price

    if total_electricity >= 50000:
        discount = 3.0
    else:
        discount = 0.0

    final_price = total_price * (1 - discount/100)

    return total_electricity, discount, final_price
    

def main():
    while True:
        print("""
        ==== SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN ====
        1. Xem danh sách thiết bị giám sát
        2. Cập nhật chỉ số điện tiêu thụ (Check-in)
        3. Kích hoạt trạng thái cảnh báo quá tải
        4. Tính tổng lượng điện & Chi phí năng lượng
        5. Thoát chương trình   
        """)

        choice = input("Mời chọn chức năng (1 - 5): ")

        match choice:
            case "1":
                show_devices(devices)
            case "2":
                update_indices(devices)
            case "3":
                trigger_overload_alert(devices)
            case "4":
                total_electricity, discount, final_price = calculate_energy_financials(devices)

                print("---- BÁO CÁO TÀI CHÌNH NĂNG LƯỢNG ----")
                print(f"+ Tổng lượng điện tiêu thụ thực tế: {total_electricity}")
                print(f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount}")
                print(f"+ Tổng chi phí năng lượng phải trả sau khi chiết khấu: {final_price}")

            case "5":
                print("Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor!")
                print("[Chương trình kết thúc]")
                break
            case _:
                print(" Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")
if __name__ == "__main__":
    main()