from book import Book
from student import Student
from library import Library

def main():
    lib = Library()
    while True:
        print("\n========== LIBRARY MANAGEMENT ==========")
        print("1. Add Book | 2. View Books | 9. Borrow | 10. Return | 0. Exit")
        choice = input("Chọn chức năng: ")
        
        try:
            if choice == '1':
                bid = input("Mã sách: ")
                title = input("Tên sách: ")
                author = input("Tác giả: ")
                qty = int(input("Số lượng: ")) # Xử lý ngoại lệ kiểu dữ liệu
                lib.add_book(Book(bid, title, author, qty))
            
            elif choice == '2':
                for b in lib.books.values():
                    print(b.show_info())
            
            # Thêm các case 3-8 tương tự...
            
        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Có lỗi xảy ra: {e}")

if __name__ == "__main__":
    main()