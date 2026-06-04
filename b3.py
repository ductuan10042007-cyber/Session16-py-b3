patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    gender = gender_input.strip().lower()

    if gender == "nam":
        return True, "Nam"
    elif gender == "nu":
        return True, "Nu"

    return False, None


def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()

    for i in range(len(patient_list)):
        if patient_list[i][0] == patient_id:
            return i

    return -1


def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for i in range(len(patient_list)):
        p = patient_list[i]

        print(
            str(i + 1) + ". Mã: " + p[0] +
            " | Tên: " + p[1] +
            " | Giới tính: " + p[2] +
            " | Bệnh: " + p[3]
        )


def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()

    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender_input = input("Nhập giới tính Nam/Nu: ")

        valid, gender = validate_gender(gender_input)

        if valid:
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    if disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list.append([patient_id, name, gender, disease])

    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print("Không tìm thấy hồ sơ mang mã BN!")
        return

    print("Tên bệnh nhân:", patient_list[index][1])
    print("Chẩn đoán hiện tại:", patient_list[index][3])

    new_disease = input("Nhập chẩn đoán mới: ").strip().capitalize()

    if new_disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_disease

    print("Cập nhật chẩn đoán thành công!")


def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip().lower()

    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    for patient in patient_list:
        if keyword in patient[3].lower():
            count += 1
            print(
                str(count) + ". Mã: " + patient[0] +
                " | Tên: " + patient[1] +
                " | Giới tính: " + patient[2] +
                " | Bệnh: " + patient[3]
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print("Có tổng cộng", count, "bệnh nhân mắc bệnh liên quan đến", keyword)


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":
        display_patients(patients)

    elif choice == "2":
        add_patient(patients)

    elif choice == "3":
        update_diagnosis(patients)

    elif choice == "4":
        search_by_disease(patients)

    elif choice == "5":
        print("Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ!")