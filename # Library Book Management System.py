# Library Book Management System

class Book:
    def __init__(self, book_id, title, author, price):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.price = price

        # Categorize book based on price
        if price >= 500:
            self.category = "Premium"
        else:
            self.category = "Standard"


class Library:
    def __init__(self):
        self.books = []

    # Add a book
    def add_book(self, book):
        self.books.append(book)

    # Display all books
    def display_books(self):
        print("\n----- Library Book Records -----")

        for book in self.books:
            print("Book ID  :", book.book_id)
            print("Title    :", book.title)
            print("Author   :", book.author)
            print("Price    :", book.price)
            print("Category :", book.category)
            print("-------------------------------")


# Create Library object
library = Library()

# Create Book objects
book1 = Book(101, "Python Programming", "John Smith", 600)
book2 = Book(102, "Data Structures", "Robert Brown", 450)
book3 = Book(103, "Database Systems", "James Miller", 700)

# Add books to library
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

# Display all books
library.display_books()