from abc import ABC, abstractmethod

class BaseInfo(ABC):
    @abstractmethod
    def show_info(self):
        pass

class Book(BaseInfo):
    def __init__(self, book_id, title, author, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.__quantity = quantity  # Encapsulation

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Số lượng không được âm!")
        self.__quantity = value

    def show_info(self): # Polymorphism
        return f"{self.book_id} | {self.title} | {self.author} | {self.__quantity}"