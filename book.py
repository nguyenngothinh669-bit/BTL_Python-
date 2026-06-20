class Book:
    def __init__(self, book_id: str, title: str, author: str, quantity: int):
        if not book_id or not book_id.strip():
            raise ValueError("Mã sách không được để trống")
        if not title or not title.strip():
            raise ValueError("Tên sách không được để trống")
        if not author or not author.strip():
            raise ValueError("Tác giả không được để trống")
        if not isinstance(quantity, int):
            raise TypeError("Số lượng phải là số nguyên")
        if quantity < 0:
            raise ValueError("Số lượng không được âm")

        self._id = book_id.strip()
        self._title = title.strip()
        self._author = author.strip()
        self.__quantity = quantity

    @property
    def id(self) -> str:
        return self._id

    @property
    def title(self) -> str:
        return self._title

    @property
    def author(self) -> str:
        return self._author

    @property
    def quantity(self) -> int:
        return self.__quantity

    def decrease_quantity(self) -> None:
        if self.__quantity <= 0:
            raise ValueError(f"Sách '{self._title}' đã hết, không thể mượn")
        self.__quantity -= 1

    def increase_quantity(self) -> None:
        self.__quantity += 1

    def show_info(self) -> str:
        return f"{self._id} | {self._title} | {self._author} | {self.__quantity}"

    def __str__(self) -> str:
        return self.show_info()
