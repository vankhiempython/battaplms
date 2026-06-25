class Library:
    def __init__(self):
        self.books = {}
        self.students = {}

    def add_book(self, book):
        self.books[book.book_id] = book

    def delete_book(self, book_id):
        if book_id in self.books:
            del self.books[book_id]
            return True
        return False

    def borrow_book(self, book_id):
        book = self.books.get(book_id)
        if book and book.quantity > 0:
            book.quantity -= 1
            return True
        return False

    def return_book(self, book_id):
        if book_id in self.books:
            self.books[book_id].quantity += 1
            return True
        return False