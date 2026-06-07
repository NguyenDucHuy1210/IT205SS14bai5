student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


def display_grades(records):
    if records["current_points"] > 1500:
        return "Thành viên ưu tú "
    elif records["current_points"] >= 500:
        return  "Thành viên tiềm năng "
    else:
        return "Cần tích lũy thêm "


def display_statements(records):
    if len(records) == 0:
        print("Danh sách học viên hiện đang trống.")
    else:     
        print("--- SAO KÊ ĐIỂM SỐ ---")
        for index, item in enumerate(records,1):
            print(f"{index}. {item["student_id"]} | Tên: {item["name"]} | Hiện có: {item["current_points"]} | Đã tiêu: {item["spent_points"]} | Hoàn trả: {item["refunded_points"]} | Hệ số: x{item["multiplier"]} | Trạng thái {display_grades(item)} ")
        print("----------------------")

def redeem_rewards(id_student, student_records):
    flag = 1
    for item in student_records:
        if id_student == item["student_id"]:
            while True:
                value = int(input("Nhập số điểm cần tiêu: "))
                if value <= item["current_points"]:
                    item["current_points"] -= value
                    flag = 0
                    print(f">> Giao dịch thành công! '{item["name"]}' đã tiêu {value} điểm. Số dư còn lại: {item["current_points"]} điểm.")
                    break
                else:
                    print("Số dư điểm không đủ để thực hiện giao dịch!")
                    continue
    if flag == 1:
        print("Không tìm thấy mã sinh viên!")

def appeal_score(id_student, student_records):
    for item in student_records:
        if id_student == item["student_id"]:
            while True:
                value = int(input("Nhập số điểm hoàn lại: "))
                if value <= item["spent_points"]:
                    item["current_points"] -= value
                    flag = 0
                    print(f">> Hoàn điểm thành công! '{item["name"]}' được cộng lại {value} điểm.")
                    break
                else:
                    print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
                    continue
    if flag == 1:
        print("Không tìm thấy mã sinh viên!")


def activate_multiplier(id_student, student_records):
    flag = 1
    for item in student_records:
        if id_student == item["student_id"]:
            while True:
                value = float(input("Nhập hệ số nhân mới (1.0 - 3.0): "))
                if value >= 1.0 and value <= 3.0:
                    item["multiplier"] = value
                    flag = 0
                    print(f">> Đã kích hoạt hệ số x{value} cho học viên '{item["name"]}'.")
                    break
                else:
                    print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
                    continue
    if flag == 1:
        print("Không tìm thấy mã sinh viên!")


def grade_assignment(id_student, student_records):
    flag = 1
    for item in student_records:
        if id_student == item["student_id"]:
            while True:
                value = int(input("Nhập số điểm gốc đạt được: "))
                if value <= 0:
                    item["current_points"] = value * item["multiplier"]
                    flag = 0
                    print(f">> Hệ số hiện tại của '{item["name"]}' là x{item["multiplier"]}. Điểm thực nhận: {item["current_points"]}.")
                    print(f">> Đã cộng {item["multiplier"]} điểm vào tài khoản!")
                    break
                else:
                    print(" vui lòng nhập số nguyên dương!")
                    continue
    if flag == 1:
        print("Không tìm thấy mã sinh viên!")

while True:
    print("""
    ===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====
    1. Hiển thị sao kê điểm số
    2. Đổi điểm lấy phần thưởng
    3. Phúc khảo bài thi (Hoàn điểm)
    4. Kích hoạt (Hệ số nhân điểm)
    5. Chấm bài (thêm điểm)
    6. Thoát chương trình
    =====================================================
    """)
    while True:
        try:
            choice = int(input("Mời nhập lựa chọn: "))
            if choice >= 1 and choice <= 6:
                break
            else:
                print("Chọn từ 1 - 6")
                continue
        except ValueError:
            print("Chọn từ 1 - 6")
    match choice:
        case 1:
            display_statements(student_records)
        case 2:
            id_student = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
            redeem_rewards(id_student, student_records)
        case 3:
            id_student = input("Nhập mã học viên cần phúc khảo: ").strip().upper()
            appeal_score(id_student, student_records)
        case 4:
            id_student = input("Nhập mã học viên nhận hệ số: ").strip().upper()
            activate_multiplier(id_student, student_records)
        case 5:
            id_student = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
            grade_assignment(id_student, student_records)
        case 6:
            print("chào tạm biệt")
            break