import unicodedata

from book import Book
from student import Student


def _normalize(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text)
    without_marks = "".join(char for char in decomposed if unicodedata.category(char) != "Mn")
    return without_marks.lower().replace("đ", "d").replace("Đ", "D")


class BookNotFoundError(Exception):
    pass


class StudentNotFoundError(Exception):
    pass


class Library:
    def __init__(self):
        self._books: dict[str, Book] = {}
        self._students: dict[str, Student] = {}

    def add_book(self, book_id: str, title: str, author: str, quantity: int) -> Book:
        if book_id in self._books:
            raise ValueError(f"Mã sách '{book_id.upper()}' đã tồn tại")
        book = Book(book_id.upper(), title.title(), author.title(), quantity)
        self._books[book.id] = book
        return book

    def get_all_books(self) -> list[Book]:
        return list(self._books.values())

    def find_book(self, book_id: str) -> Book:
        book = self._books.get(book_id.strip())
        if book is None:
            raise BookNotFoundError(f"Không tìm thấy sách với mã '{book_id}'")
        return book

    def delete_book(self, book_id: str) -> Book:
        book = self.find_book(book_id)
        del self._books[book.id]
        return book

    def search_books(self, keyword: str) -> list[Book]:
        normalized_keyword = _normalize(keyword.strip())
        return [
            book
            for book in self._books.values()
            if normalized_keyword in _normalize(book.id)
            or normalized_keyword in _normalize(book.title)
            or normalized_keyword in _normalize(book.author)
        ]

    def add_student(self, student_id: str, name: str, class_name: str) -> Student:
        if student_id in self._students:
            raise ValueError(f"Mã sinh viên '{student_id}' đã tồn tại")
        student = Student(student_id, name, class_name)
        self._students[student.id] = student
        return student

    def get_all_students(self) -> list[Student]:
        return list(self._students.values())

    def find_student(self, student_id: str) -> Student:
        student = self._students.get(student_id.strip())
        if student is None:
            raise StudentNotFoundError(f"Không tìm thấy sinh viên với mã '{student_id}'")
        return student

    def delete_student(self, student_id: str) -> Student:
        student = self.find_student(student_id)
        del self._students[student.id]
        return student

    def search_students(self, keyword: str) -> list[Student]:
        normalized_keyword = _normalize(keyword.strip())
        return [
            student
            for student in self._students.values()
            if normalized_keyword in _normalize(student.id)
            or normalized_keyword in _normalize(student.name)
            or normalized_keyword in _normalize(student.class_name)
        ]

    def borrow_book(self, student_id: str, book_id: str) -> Book:
        student = self.find_student(student_id)
        book = self.find_book(book_id)
        book.decrease_quantity()
        student.borrow_book(book.id)
        return book

    def return_book(self, student_id: str, book_id: str) -> Book:
        student = self.find_student(student_id)
        book = self.find_book(book_id)
        if not student.has_borrowed(book_id):
            raise ValueError(f"Sinh viên '{student_id}' chưa mượn sách '{book_id}'")
        book.increase_quantity()
        student.return_book(book.id)
        return book
