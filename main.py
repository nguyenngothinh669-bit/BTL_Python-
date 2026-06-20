from library import Library, BookNotFoundError, StudentNotFoundError
from seed_data import load_sample_data
from table import render_table

BOOK_HEADERS = ["Mã sách", "Tên sách", "Tác giả", "Số lượng"]
STUDENT_HEADERS = ["Mã SV", "Họ tên", "Lớp"]


def book_to_row(book) -> list[str]:
    return [book.id, book.title, book.author, str(book.quantity)]


def student_to_row(student) -> list[str]:
    return [student.id, student.name, student.class_name]


def input_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip().upper()
        if value:
            return value
        print("Giá trị không được để trống. Vui lòng nhập lại.")


def input_quantity(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f"'{raw}' không phải là số nguyên hợp lệ. Vui lòng nhập lại.")
            continue
        if value < 0:
            print("Số lượng không được âm. Vui lòng nhập lại.")
            continue
        return value


def add_book(library: Library) -> None:
    book_id = input_non_empty("Mã sách: ")
    title = input_non_empty("Tên sách: ")
    author = input_non_empty("Tác giả: ")
    quantity = input_quantity("Số lượng: ")
    try:
        library.add_book(book_id, title, author, quantity)
        print(f"Đã thêm sách '{title.title()}' thành công.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def view_books(library: Library) -> None:
    books = library.get_all_books()
    if not books:
        print("Thư viện chưa có sách nào.")
        return
    rows = [book_to_row(book) for book in books]
    print(render_table(BOOK_HEADERS, rows))


def search_book(library: Library) -> None:
    keyword = input_non_empty("Nhập từ khóa tìm sách (mã/tên/tác giả): ")
    results = library.search_books(keyword)
    if not results:
        print(f"Thông báo: Không tìm thấy sách nào khớp với '{keyword}'")
        return
    print(f"Tìm thấy {len(results)} sách phù hợp:")
    rows = [book_to_row(book) for book in results]
    print(render_table(BOOK_HEADERS, rows))


def delete_book(library: Library) -> None:
    book_id = input_non_empty("Nhập mã sách cần xóa: ")
    try:
        book = library.delete_book(book_id)
        print(f"Đã xóa sách '{book.title}' thành công.")
    except BookNotFoundError as error:
        print(f"Thông báo: {error}")


def add_student(library: Library) -> None:
    student_id = input_non_empty("Mã sinh viên: ")
    name = input_non_empty("Họ tên: ")
    class_name = input_non_empty("Lớp: ")
    try:
        library.add_student(student_id, name, class_name)
        print(f"Đã thêm sinh viên '{name}' thành công.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def view_students(library: Library) -> None:
    students = library.get_all_students()
    if not students:
        print("Chưa có sinh viên nào.")
        return
    rows = [student_to_row(student) for student in students]
    print(render_table(STUDENT_HEADERS, rows))


def search_student(library: Library) -> None:
    keyword = input_non_empty("Nhập từ khóa tìm sinh viên (mã/họ tên/lớp): ")
    results = library.search_students(keyword)
    if not results:
        print(f"Thông báo: Không tìm thấy sinh viên nào khớp với '{keyword}'")
        return
    print(f"Tìm thấy {len(results)} sinh viên phù hợp:")
    rows = [student_to_row(student) for student in results]
    print(render_table(STUDENT_HEADERS, rows))


def delete_student(library: Library) -> None:
    student_id = input_non_empty("Nhập mã sinh viên cần xóa: ")
    try:
        student = library.delete_student(student_id)
        print(f"Đã xóa sinh viên '{student.name}' thành công.")
    except StudentNotFoundError as error:
        print(f"Thông báo: {error}")


def borrow_book(library: Library) -> None:
    student_id = input_non_empty("Mã sinh viên: ")
    book_id = input_non_empty("Mã sách cần mượn: ")
    try:
        book = library.borrow_book(student_id, book_id)
        print(f"Mượn sách '{book.title}' thành công. Số lượng còn lại: {book.quantity}")
    except (BookNotFoundError, StudentNotFoundError) as error:
        print(f"Thông báo: {error}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def return_book(library: Library) -> None:
    student_id = input_non_empty("Mã sinh viên: ")
    book_id = input_non_empty("Mã sách cần trả: ")
    try:
        book = library.return_book(student_id, book_id)
        print(f"Trả sách '{book.title}' thành công. Số lượng hiện tại: {book.quantity}")
    except (BookNotFoundError, StudentNotFoundError) as error:
        print(f"Thông báo: {error}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def print_menu() -> None:
    print("\n========== LIBRARY MANAGEMENT ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Add Student")
    print("6. View Students")
    print("7. Search Student")
    print("8. Delete Student")
    print("9. Borrow Book")
    print("10. Return Book")
    print("0. Exit")


def main() -> None:
    library = Library()
    load_sample_data(library)
    print("Đã nạp dữ liệu mẫu: 5 sách, 3 sinh viên, 2 lượt mượn.")
    actions = {
        "1": add_book,
        "2": view_books,
        "3": search_book,
        "4": delete_book,
        "5": add_student,
        "6": view_students,
        "7": search_student,
        "8": delete_student,
        "9": borrow_book,
        "10": return_book,
    }

    while True:
        print_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "0":
            print("Tạm biệt!")
            break

        action = actions.get(choice)
        if action is None:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
            continue

        action(library)


if __name__ == "__main__":
    main()
