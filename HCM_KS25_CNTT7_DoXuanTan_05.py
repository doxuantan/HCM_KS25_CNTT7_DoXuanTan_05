work_list = [
    {"id": "TS001",
     "name_work": "Thiet ke giao dien app",
     "name_employee": "Nguyen Van A",
     "days_complete": 10,
     "days_actual": 14,
     "schedule_deviation": 4,
     "status": "Quá hạn"},

     {"id": "TS002",
     "name_work": "Lap trinh robot",
     "name_employee": "Trần Thị B",
     "days_complete": 9,
     "days_actual": 6,
     "schedule_deviation": 8,
     "status": "Quá hạn"}
]

# chức năng 1:
def display_work():
    if len(work_list) == 0:
        print('Danh sách rỗng!')
    print(' --- DANH SÁCH CÔNG VIỆC --- ')
    for i in range(len(work_list)):
        print(f'ID: {work_list[i]['id']:<4} | Tên Công Việc: {work_list[i]['name_work']:<24} | Nhân viên: {work_list[i]['name_employee']:<15} | Ngày dự kiến: {work_list[i]['days_complete']:<5} | Ngày thực tế: {work_list[i]['days_actual']:<5} | Chênh lệch: {work_list[i]['schedule_deviation']} | Trạng thái: {work_list[i]['status']}')

# chức năng 2
def add_work():
    while True:
        input_id = input('Nhập vào mã TS: ').upper().strip()
        if input_id == "":
            print('Mã công việc không được để trống!')
            continue
        is_found = True
        for i in range(len(work_list)):
            if input_id == work_list[i]['id']:
                is_found = False
                break
        if is_found == False:
            print("Mã công việc không được trùng!")
            continue

        while True:
            input_name_work = input('Nhập vào tên công việc: ')
            if input_name_work == "":
                print("Tên công việc không được để trống!")
                continue
            break
        while True:
            input_name_employee = input('Nhập vào tên nhân viên: ')
            if input_name_employee == "":
                print("Tên nhân viên không được để trống!")
                continue
            break
        while True:
            input_days_complete = input('Nhập vào số ngày dự kiến hoàn thành: ')
            try:
                input_days_complete = int(input_days_complete)
                if input_days_complete < 0:
                    print("Số ngày dự kiến hoàn thành không được âm!")
                    continue
            except ValueError:
                print('Ngày dự kiến hoàn thành phải là số nguyên!')
                continue
            break
        while True:
            input_days_actual = input('Nhập vào số ngày Thực tế hoàn thành: ')
            try:
                input_days_actual = int(input_days_actual)
                if input_days_actual < 0:
                    print("Số ngày thực tế không được âm!")
                    continue
            except ValueError:
                print('Ngày thực tế phải là số nguyên!')
                continue
            break
        add_schedule_deviation = input_days_actual - input_days_complete
        if add_schedule_deviation > 3:
            work_list[i]['status'] = 'Quá hạn'
        elif add_schedule_deviation > 1 or add_schedule_deviation < 3:
            work_list[i]['status'] = 'Cần tăng tốc'
        elif add_schedule_deviation == 0:
            work_list[i]['status'] = 'Bình thường'
        else:
            work_list[i]['status'] = 'Hoàn thành sớm'

        new_work_list = {
            "id": input_id,
            "name_work": input_name_work,
            "name_employee": input_name_employee,
            "days_complete": input_days_complete,
            "days_actual": input_days_actual,
            "schedule_deviation": add_schedule_deviation,
            "status": work_list[i]['status']
            }
        work_list.append(new_work_list)
        print('---> THÊM THÀNH CÔNG')
        break
# Chức năng 3
def update_work():
    while True:
        input_id = input("Nhập vào mã TS muốn cập nhật: ").upper().strip()
        if input_id == "":
            print('Mã công việc không được để trống!')
            continue
        is_found = True
        for i in range(len(work_list)):
            if input_id == work_list[i]['id']:
                is_found = False
                while True:
                    name_employee_new = input('Nhập vào tên nhân viên mới: ')
                    if name_employee_new == "":
                        print("Tên nhân viên không được để trống!")
                        continue
                    break
                while True:
                    days_complete_new = input('Nhập vào số ngày dự kiến hoàn thành: ')
                    try:
                        days_complete_new = int(days_complete_new)
                        if days_complete_new < 0:
                            print("Số ngày dự kiến hoàn thành không được âm!")
                            continue
                    except ValueError:
                            print('Ngày dự kiến hoàn thành phải là số nguyên!')
                            continue
                    break
                while True:
                    days_actual_new = input('Nhập vào số ngày Thực tế hoàn thành: ')
                    try:
                        days_actual_new = int(days_actual_new)
                        if days_actual_new < 0:
                            print("Số ngày thực tế không được âm!")
                            continue
                    except ValueError:
                        print('Ngày thực tế phải là số nguyên!')
                        continue
                    break
                work_list[i]['name_employee'] = name_employee_new
                work_list[i]['days_complete'] = days_complete_new
                work_list[i]['days_actual'] = days_actual_new
                new_schedule_deviation = days_actual_new - days_complete_new
                work_list[i]['schedule_deviation'] = new_schedule_deviation
                print('---> Cập nhật thành công')
                break


        if is_found == True:
            print('Không tìm thấy id công việc cần cập nhât!')
            continue
        break 
# Chức năng 4:
def del_work():
    while True:
        input_id = input('Nhập vào id công việc cần xóa: ').upper().strip()
        if input_id == "":
            print('id không được để trống!')
            continue
        is_found = True
        for i in range(len(work_list)):
            if input_id == work_list[i]['id']:
                is_found = False
                confrim = input('Bạn có chắc muốn xóa công việc này không? (y/n): ').lower()
                if confrim == "y":
                    print("ĐANG TIẾN HÀNH XÓA...")
                    work_list.pop(i)
                    print('-> Xóa thành công')
                    break
                elif confrim == 'n':
                    print("Bạn chọn hủy xóa công việc!")
                    break
                else:
                    print("Bạn phải chọn y hoặc n")
                break

        if is_found:
            print('Không tìm thấy id cần xóa!')
            continue
        break
# Chức năng 5
def search_work():
    while True:
        title_search = f' Tìm kiếm công việc '.center(50, '=')
        choose = input(f"""
{title_search}
1. Tìm theo id
2. Tìm theo tên
3. Thoát
{'=' * len(title_search)}
Chọn chức năng: """)
        match choose:
            case "1":
                while True:
                    input_find_id = input('Nhập id công việc cần tìm kiếm: ').upper().strip()
                    if input_find_id == "":
                        print('ID công việc không được để trống!')
                        continue
                    is_found = True
                    for i in range(len(work_list)):
                        if input_find_id == work_list[i]['id']:
                            is_found = False
                            print('Tìm thấy công việc...')
                            print(f'ID: {work_list[i]['id']:<4} | Tên Công Việc: {work_list[i]['name_work']:<24} | Nhân viên: {work_list[i]['name_employee']:<15} | Ngày dự kiến: {work_list[i]['days_complete']:<5} | Ngày thực tế: {work_list[i]['days_actual']:<5} | Chênh lệch: {work_list[i]['schedule_deviation']} | Trạng thái: {work_list[i]['status']}')
                            break
                    if is_found:
                        print('Không tìm thấy công việc!')
                        continue
                    break
            case "2":
                while True:
                    input_find_name = input('Nhập tên nhân viên cần tìm kiếm: ')
                    if input_find_name == "":
                        print('ID công việc không được để trống!')
                        continue
                    is_found = True
                    for i in range(len(work_list)):
                        if input_find_name in work_list[i]['name_employee']:
                            is_found = False
                            print('Tìm thấy công việc...')
                            print(f'ID: {work_list[i]['id']:<4} | Tên Công Việc: {work_list[i]['name_work']:<24} | Nhân viên: {work_list[i]['name_employee']:<15} | Ngày dự kiến: {work_list[i]['days_complete']:<5} | Ngày thực tế: {work_list[i]['days_actual']:<5} | Chênh lệch: {work_list[i]['schedule_deviation']} | Trạng thái: {work_list[i]['status']}')
                            break
                    if is_found:
                        print('Không tìm thấy công việc!')
                        continue
                    break
            case "3":
                print('Cảm ơn bạn đã sử dụng tính năng tìm kiếm')
                break
            case _:
                print('Lựa chọn không hợp lệ!')
def statistical_work():
    count_complete = 0
    count_default = 0
    count_speed = 0
    count_overdue = 0
    for i in range(len(work_list)):
        if work_list[i]['status'] == 'Hoành thành sớm':
            count_complete += 1
        elif work_list[i]['status'] == 'Bình thường':
            count_default += 1
        elif work_list[i]['status'] == 'Cần tăng tốc':
            count_speed += 1
        else:
            work_list[i]['status'] == 'Quá hạn'
            count_overdue += 1
    print(f'SL Hoàn thành sớm: {count_complete}')
    print(f'SL Bình thường: {count_default}')
    print(f'SL Cần tăng tốc: {count_speed}')
    print(f'SL Quá hạn: {count_overdue}')

while True:
    title = f' QUẢN LÝ TIẾN ĐỘ CÔNG VIỆC '.center(50, '=')
    choice = input(f"""
{title}
1. Hiển thị danh sách công việc
2. Thêm mới công việc 
3. Cập nhật tiến độ thực tế
4. Xóa công việc khỏi dự án
5. Tìm kiếm công việc
6. Thống kê trạng thái tiến độ
7. Phân loại tiến độ tự động
8. Thoát chương trình
Chọn chức năng: """)
    match choice:
        case "1":
            display_work()
        case "2":
            add_work()
        case "3":
            update_work()
        case "4":
            del_work()
        case "5":
            search_work()
        case "6":
            statistical_work()
        case "8":
            print('Cảm ơn bạn đã sử dụng tính năng')
            break
        case _:
            print('Lựa chọn không hợp lệ! Vui lòng chọn lại')

