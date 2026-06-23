

class LibraryBorrow:
    def __init__(self, id, reader_name , book_name , borrow_days , late_days , fine_per_day ):
        self.id = id
        self.reader_name = reader_name
        self.book_name = book_name
        self.borrow_days = borrow_days
        self.late_days = late_days
        self.fine_per_day = fine_per_day
        self.total_fine = 0
        self.fine_type  = ''
        self.calculate_fine()
        self.classify_fine()

    def calculate_fine(self):
        self.total_fine = self.late_days * self.fine_per_day

    def classify_fine(self):
        if self.total_fine == 0:
            self.fine_type = 'Không phạt'
        elif  self.total_fine > 200000:
            self.fine_type = 'Nặng'
        elif self.total_fine >= 50000:
            self.fine_type = 'Trung bình'
        else:
            self.fine_type = 'Nhẹ'


class LibraryBorrowManager:
    def __init__(self):
        self.borrow_records = []  

    def show_all(self):
        if not self.borrow_records:
            print("Danh sách phiếu mượn đang rỗng!")
        else:
            print('-'*150)
            print(f"{'Mã phiếu mượn':<15} | {'Họ tên bạn đọc':<15} | {'Tên sách':<15} | {'Số ngày mượn':<15} | {'Số ngày trễ hạn':<15} | {'Tiền phạt mỗi ngày':<15} | {'Tổng tiền phạt':<15} | {'Phân loại mức phạt':<15}")
            print('-'*150)
            for record in self.borrow_records:
                print(f"{record.id:<15} | {record.reader_name:<15} | {record.book_name:<15} | {record.borrow_days:<15} | {record.late_days:<15} | {record.fine_per_day:<18} | {record.total_fine:<15} | {record.fine_type:<15}")
            print('-'*150)

    def add_borrow_record(self, record):
        self.borrow_records.append(record)

    def update_borrow_record(self, id, new_borrow_days, new_late_days, new_fine_per_day):
        for record in self.borrow_records:
            if id.strip().upper() == record.id.strip().upper():
                record.borrow_days = new_borrow_days
                record.late_days = new_late_days
                record.fine_per_day = new_fine_per_day
                record.calculate_fine()
                record.classify_fine()
                return True
        return False

    def delete_borrow_record(self, record):
        self.borrow_records.remove(record)

    def search_borrow_record(self):
        keyword = input("Nhập từ khóa cần tìm kiếm: ").strip().upper()

        while keyword == '':
            keyword = input("Từ khóa tìm kiếm KHÔNG được để trống! Vui lòng nhập lại từ khóa: ").strip().upper()

        found = False
        print('-'*150)
        print(f"{'Mã phiếu mượn':<15} | {'Họ tên bạn đọc':<15} | {'Tên sách':<15} | {'Số ngày mượn':<15} | {'Số ngày trễ hạn':<15} | {'Tiền phạt mỗi ngày':<15} | {'Tổng tiền phạt':<15} | {'Phân loại mức phạt':<15}")
        print('-'*150)
        for record in self.borrow_records:
            if (keyword in record.reader_name.strip().upper()) or (keyword in record.book_name.strip().upper()):
                found = True
                print(f"{record.id:<15} | {record.reader_name:<15} | {record.book_name:<15} | {record.borrow_days:<15} | {record.late_days:<15} | {record.fine_per_day:<18} | {record.total_fine:<15,} | {record.fine_type:<15}")
        print('-'*150)

        if not found:
            print("Không tìm thấy phiếu mượn phù hợp!")



def validate_borrow_days(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 1 or value > 365:
                print("Số ngày đã mượn phải là số nguyên từ 1 đến 365!")
            else:
                return value
        except ValueError:
            print("Số ngày mượn phải là dạng Số nguyên từ 1-365!")

def validate_late_days(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0 or value > 365:
                print("Số ngày trễ hạn phải là số nguyên từ 0 đến 365!")
            else:
                return value
        except ValueError:
            print("Số ngày trễ hạn phải là dạng Số nguyên từ 0-365!")

def validate_fine_per_day(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0 :
                print("Tiền phạt mỗi ngày trễ phải lớn hơn hoặc bằng 0!")
            else:
                return value
        except ValueError:
            print("Tiền phạt mỗi ngày trễ phải là dạng số (>=0)!")

def add_record_list(manager):
    id = input("Nhập MÃ phiếu mượn: ").strip().upper()

    while id == '':
        id = input("MÃ phiếu không được để trống! Vui lòng nhập lại MÃ phiếu mượn: ").strip().upper()

    for record in manager.borrow_records:
        if id == record.id.strip().upper():
            print(f"MÃ phiếu mượn {id} đã tồn tại!")
            return
    
    reader_name = input("Nhập Họ tên bạn đọc: ").strip().title()
    while reader_name == '':
        reader_name = input("Tên bạn đọc không được để trống! Vui lòng nhập lại Tên bạn đọc: ").strip().title()

    book_name = input("Nhập Tên sách: ").strip().title()
    while book_name == '':
        book_name = input("Tên sách không được để trống! Vui lòng nhập lại Tên sách: ").strip().title()

    borrow_days = validate_borrow_days("Nhập số ngày đã mượn: ")

    late_days = validate_late_days("Nhập số ngày trễ hạn: ")

    while late_days > borrow_days:
        late_days = validate_late_days("Số ngày trễ hạn không được lớn hơn số ngày đã mượn! Vui lòng nhập lại ngày trễ hạn: ")
    
    fine_per_day = validate_fine_per_day("Nhập Tiền phạt mỗi ngày trễ: ")

    new_record = LibraryBorrow(id, reader_name, book_name, borrow_days, late_days, fine_per_day)

    manager.add_borrow_record(new_record)
    print("Thêm phiếu mượn thành công!")



def update_record_list(manager):
    id = input("Nhập MÃ phiếu mượn cần Cập nhật: ").strip().upper()

    while id == '':
        id = input("MÃ phiếu không được để trống! Vui lòng nhập lại MÃ phiếu mượn: ").strip().upper()
    found = False
    for record in manager.borrow_records:
        if id == record.id.strip().upper():
            found = True
            print(f"Tên bạn đọc: {record.reader_name}")
            print(f"Tên sách: {record.book_name}")

            borrow_days = validate_borrow_days("Nhập số ngày đã mượn mới: ")

            late_days = validate_late_days("Nhập số ngày trễ hạn mới: ")

            while late_days > borrow_days:
                late_days = validate_late_days("Số ngày trễ hạn không được lớn hơn số ngày đã mượn! Vui lòng nhập lại ngày trễ hạn: ")
            
            fine_per_day = validate_fine_per_day("Nhập Tiền phạt mỗi ngày trễ mới: ")

            manager.update_borrow_record(id, borrow_days, late_days, fine_per_day)
            print("Cập nhật phiếu mượn thành công!")

    if not found:
        print("Không tìm thấy phiếu mượn cần cập nhật!")



def delete_record_list(manager):
    id = input("Nhập MÃ phiếu mượn muốn XÓA: ").strip().upper()

    while id == '':
        id = input("MÃ phiếu không được để trống! Vui lòng nhập lại MÃ phiếu mượn: ").strip().upper()
    found = False
    for record in manager.borrow_records:
        if id == record.id.strip().upper():
            found = True
            check = input("Bạn có chắc muốn xóa phiếu mượn này không? (Y/N):").strip().upper()
            
            match check:
                case 'Y':
                    manager.delete_borrow_record(record)
                    print(f"Xóa phiếu mượn {id} thành công!")
                case 'N':
                    print("Đã hủy thao tác!")
                case _:
                    print("[Thông báo]: Lựa chọn không hợp lệ!")
            break
    if not found:
        print("Không tìm thấy phiếu mượn cần xóa!")


def main():
    manager = LibraryBorrowManager()
    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách phiếu mượn
2. Thêm phiếu mượn mới
3. Cập nhật phiếu mượn
4. Xóa phiếu mượn
5. Tìm kiếm phiếu mượn
6. Thoát
=====================================
Nhập lựa chọn của bạn:""")
        match choice:
            case '1':
                manager.show_all()
            case '2':
                add_record_list(manager)
            case '3':
                update_record_list(manager)
            case '4':
                delete_record_list(manager)
            case '5':
                manager.search_borrow_record()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý thư viện!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập từ (1-6): ")


if __name__ == "__main__":
    main()








