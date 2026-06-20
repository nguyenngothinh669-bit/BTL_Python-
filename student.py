from person import Person


class Student(Person):
    def __init__(self, student_id: str, name: str, class_name: str):
        if not student_id or not student_id.strip():
            raise ValueError("Mã sinh viên không được để trống")
        if not name or not name.strip():
            raise ValueError("Họ tên không được để trống")
        if not class_name or not class_name.strip():
            raise ValueError("Lớp không được để trống")

        super().__init__(student_id.strip(), name.strip())
        self._class_name = class_name.strip()
        self._borrowed_books = []

    @property
    def class_name(self) -> str:
        return self._class_name

    @property
    def borrowed_books(self) -> list:
        return list(self._borrowed_books)

    def borrow_book(self, book_id: str) -> None:
        self._borrowed_books.append(book_id)

    def return_book(self, book_id: str) -> None:
        if book_id in self._borrowed_books:
            self._borrowed_books.remove(book_id)

    def has_borrowed(self, book_id: str) -> bool:
        return book_id in self._borrowed_books

    def show_info(self) -> str:
        return f"{self._id} | {self._name} | {self._class_name}"

    def __str__(self) -> str:
        return self.show_info()
