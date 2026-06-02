beach_car = [
    {
        "id": 1,
        "plate": "29A-12345",
        "type": 1,          
        "entry_time": 8     
    },
    {
        "id": 2,
        "plate": "30B-99999",
        "type": 2,          
        "entry_time": 9     
    }
]
price_car = {1: 5000, 2: 15000}
id = 3

while True:
    print("\n" + "="*35)
    print("QUẢN LÝ BÃI XE - SMART PARKING")
    print("="*35)
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Bao cao ton kho (Hien thị danh sách)")
    print("3. Tìm kiêm xe (Theo bien sô)")
    print("4. Check-out (Xử lý xe ra & Tính phí)")
    print("5. Thoát chương trinh")
    print("="*35)
    
    choice = input("Nhập Lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        print("\n--- CHỨC NĂNG: CHECK-IN ---")
        license_plate = input("Nhập biển số: ").strip().upper()
        if not license_plate:
            print("Biển số không được để trống!")
            continue
        
        plate_exists = False
        for car in beach_car:
            if car["plate"] == license_plate:
                plate_exists = True
                break 
                
        if plate_exists:
            print("Xe với biển số này đã tồn tại trong bãi!")
            continue

        vehicle_type_valid = False
        vehicle_type = 0
        while not vehicle_type_valid:
            type_input = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
            if type_input.isdigit():
                vehicle_type = int(type_input)
                if vehicle_type in [1, 2]:
                    vehicle_type_valid = True
                    continue
            print("Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")

        entry_time_valid = False
        entry_time = 0
        while not entry_time_valid:
            time_input = input("Nhập giờ vào (0-24): ").strip()
            if time_input.isdigit():
                entry_time = int(time_input)
                if 0 <= entry_time <= 24:
                    entry_time_valid = True
                    continue
            print("Giờ vào phải là một số nguyên từ 0 đến 24!")

        beach_car.append({
            "id" : id,
            "plate" : license_plate,
            "type" : vehicle_type,
            "entry_time" : entry_time
        })
        print(f"Xe [{license_plate}] đã được đăng ký vào bãi")
        id += 1

    elif choice == "2":
        print("\n--- DANH SÁCH PHƯƠNG TIỆN ĐANG ĐỖ ---")
        if not beach_car:
            print("Hiện tại không có xe nào trong bãi")
            continue
            
        print("-" * 50)
        print(f"{'ID':<5} | {'Biển số xe ':<15} | {'Loại xe':<10} | {'Giờ vào'}")
        print("-" * 50)
        for record in beach_car:
            type_str = "Xe máy" if record["type"] == 1 else "Ô tô"
            print(f"{record['id']:<5} | {record['plate']:<15} | {type_str:<10} | {record['entry_time']:>3}h")
        print("-" * 50)

    elif choice == "3":
        print("\n--- CHỨC NĂNG: TÌM KIẾM PHƯƠNG TIỆN ---")
        if not beach_car:
            print("Bãi xe hiện đang trống.")
            continue

        plate = input("Nhập biển số cần tìm: ").strip().upper()
        
        record = None
        for car in beach_car:
            if car["plate"] == plate:
                record = car
                break
        
        if record is not None:
            type_str = "Xe máy" if record["type"] == 1 else "Ô tô"
            print(f"\nThông tin chi tiết: ID: {record['id']}, PLATE: {record['plate']}, TYPE: {type_str}, ENTRY_TIME: {record['entry_time']}h")
        else:
            print(f"Không tìm thấy biển số [{plate}] trong hệ thống!")

    elif choice == "4":
        print("\n--- CHỨC NĂNG: CHECK-OUT ---")
        if not beach_car:
            print("Bãi xe hiện đang trống. Không có xe để check-out.")
            continue
            
        out_plate = input("Nhập biển số xe cần ra: ").strip().upper()
        
        record = None
        for car in beach_car:
            if car["plate"] == out_plate:
                record = car
                break
        
        if record is not None:
            entry_time = record["entry_time"]
            vehicle_type = record["type"]
            vehicle_id = record["id"]

            exit_time_valid = False
            exit_time = 0
            while not exit_time_valid:
                exit_input = input("Nhập giờ ra: ").strip()
                if exit_input.isdigit():
                    exit_time = int(exit_input)
                    if 0 <= exit_time <= 24:
                        if exit_time >= entry_time:
                            exit_time_valid = True
                            continue
                        else:
                            print("Giờ ra phải sau hoặc bằng giờ vào!")
                            continue
                print("Giờ ra không hợp lệ. Phải là số nguyên từ 0-24 và lớn hơn hoặc bằng giờ vào!")

            duration = exit_time - entry_time
            unit_price = price_car[vehicle_type]
            total_fee = duration * unit_price

            print(f"Tổng phí phải trả: {total_fee} VNĐ")
            
            beach_car.remove(record)
            print(f"Đã xóa xe ID {vehicle_id} thành công!")
        else:
            print(f"Không tìm thấy biển số [{out_plate}] trong hệ thống!")

    elif choice == "5":
        print("End !")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")