class Book:
    def __init__(self, book_id, title, author, price, quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.price = price
        self.quantity = quantity


class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        price = input("Enter Price: ")
        quantity = input("Enter Quantity: ")

        book = Book(book_id, title, author, price, quantity)
        self.books.append(book)
        print("Book added successfully.")

    def view_books(self):
        if len(self.books) == 0:
            print("No books found.")
        else:
            for book in self.books:
                print("---")
                print("Book ID:", book.book_id)
                print("Title:", book.title)
                print("Author:", book.author)
                print("Price:", book.price)
                print("Quantity:", book.quantity)

    def search_book(self):
        book_id = input("Enter Book ID to search: ")

        for book in self.books:
            if book.book_id == book_id:
                print("Book Found")
                print("Book ID:", book.book_id)
                print("Title:", book.title)
                print("Author:", book.author)
                print("Price:", book.price)
                print("Quantity:", book.quantity)
                return

        print("Book not found.")

    def update_book(self):
        book_id = input("Enter Book ID to update: ")

        for book in self.books:
            if book.book_id == book_id:
                book.title = input("Enter New Title: ")
                book.author = input("Enter New Author: ")
                book.price = input("Enter New Price: ")
                book.quantity = input("Enter New Quantity: ")
                print("Book updated successfully.")
                return

        print("Book not found.")

    def delete_book(self):
        book_id = input("Enter Book ID to delete: ")

        for book in self.books:
            if book.book_id == book_id:
                self.books.remove(book)
                print("Book deleted successfully.")
                return

        print("Book not found.")


library = Library()

while True:
    print("\nLibrary Management System")
    print("1. Add New Book")
    print("2. View All Books")
    print("3. Update Book")
    print("4. Delete Book")
    print("5. Search Book by ID")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.view_books()
    elif choice == "3":
        library.update_book()
    elif choice == "4":
        library.delete_book()
    elif choice == "5":
        library.search_book()
    elif choice == "6":
        print("Program Ended")
        break
    else:
        print("Invalid choice")