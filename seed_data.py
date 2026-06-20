from library import Library

SAMPLE_BOOKS = [
    ("B01", "Python Basic", "Nguyễn Văn A", 10),
    ("B02", "OOP Python", "Trần Văn B", 5),
    ("B03", "Clean Code", "Robert C. Martin", 3),
    ("B04", "Cấu trúc dữ liệu và giải thuật", "Lê Thị C", 7),
    ("B05", "Cơ sở dữ liệu", "Phạm Văn D", 0),
]

SAMPLE_STUDENTS = [
    ("SV01", "Nguyễn Thị Hoa", "CNTT1"),
    ("SV02", "Trần Văn Minh", "CNTT2"),
    ("SV03", "Lê Thị Lan", "CNTT1"),
]

SAMPLE_BORROWS = [
    ("SV01", "B01"),
    ("SV02", "B02"),
]


def load_sample_data(library: Library) -> None:
    for book_id, title, author, quantity in SAMPLE_BOOKS:
        library.add_book(book_id, title, author, quantity)

    for student_id, name, class_name in SAMPLE_STUDENTS:
        library.add_student(student_id, name, class_name)

    for student_id, book_id in SAMPLE_BORROWS:
        library.borrow_book(student_id, book_id)
