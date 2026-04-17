'''
Program: Basic Library Management System
Features: Borrow, Return, Search books using file handling
'''

import os

class Library:
    def __init__(self, filename="books.txt"):
        self.filename = filename

        # Create file if not exists
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as file:
                file.write("Python Basics\nData Science\nAI Fundamentals\n")

    # View all books
    def view_books(self):
        try:
            with open(self.filename, "r") as file:
                print("\nAvailable Books:")
                print(file.read())
        except:
            print("Error reading file!")

    # Search book
    def search_book(self, book_name):
        try:
            with open(self.filename, "r") as file:
                books = file.readlines()

            for book in books:
                if book_name.lower() in book.lower():
                    print("Book found!")
                    return

            print("Book not found!")

        except:
            print("Error!")

    # Borrow book (remove from file)
    def borrow_book(self, book_name):
        try:
            with open(self.filename, "r") as file:
                books = file.readlines()

            with open(self.filename, "w") as file:
                found = False
                for book in books:
                    if book_name.lower() not in book.lower():
                        file.write(book)
                    else:
                        found = True

            if found:
                print("Book borrowed successfully!")
            else:
                print("Book not found!")

        except:
            print("Error!")

    # Return book (add to file)
    def return_book(self, book_name):
        try:
            with open(self.filename, "a") as file:
                file.write(book_name + "\n")

            print("Book returned successfully!")

        except:
            print("Error!")


# Main program
lib = Library()

while True:
    print("\n1. View Books")
    print("2. Search Book")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        lib.view_books()

    elif choice == "2":
        name = input("Enter book name: ")
        lib.search_book(name)

    elif choice == "3":
        name = input("Enter book name: ")
        lib.borrow_book(name)

    elif choice == "4":
        name = input("Enter book name: ")
        lib.return_book(name)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")