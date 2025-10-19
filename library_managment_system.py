import json
import os

# ==============================
# LIBRARY MANAGEMENT SYSTEM
# ==============================

DATA_FILE = "library_data.json"


class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"[{self.book_id}] {self.title} by {self.author} - {status}"


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def __str__(self):
        return f"Member ID: {self.member_id} | Name: {self.name}"


class Library:
    def __init__(self):
        self.books = []
        self.members = []
        self.load_data()

    # ----------------- FILE HANDLING -----------------
    def save_data(self):
        """Save all books and members to JSON file"""
        data = {
            "books": [
                {
                    "book_id": b.book_id,
                    "title": b.title,
                    "author": b.author,
                    "available": b.available,
                }
                for b in self.books
            ],
            "members": [
                {
                    "member_id": m.member_id,
                    "name": m.name,
                    "borrowed_books": [b.book_id for b in m.borrowed_books],
                }
                for m in self.members
            ],
        }

        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)

    def load_data(self):
        """Load books and members from JSON file"""
        if not os.path.exists(DATA_FILE):
            return
        with open(DATA_FILE, "r") as f:
            data = json.load(f)

        # Load books
        for b in data.get("books", []):
            self.books.append(Book(b["book_id"], b["title"], b["author"], b["available"]))

        # Load members
        for m in data.get("members", []):
            member = Member(m["member_id"], m["name"])
            for book_id in m.get("borrowed_books", []):
                book = self.find_book(book_id)
                if book:
                    member.borrowed_books.append(book)
            self.members.append(member)

    # ----------------- BOOK FUNCTIONS -----------------
    def display_all_books(self):
        if not self.books:
            print("No books in library.")
        else:
            for book in self.books:
                print(book)

    def display_available_books(self):
        available_books = [book for book in self.books if book.available]
        if not available_books:
            print("No available books right now.")
        else:
            for book in available_books:
                print(book)

    def search_books(self, keyword):
        found = [book for book in self.books if keyword.lower() in book.title.lower()]
        if not found:
            print("No matching books found.")
        else:
            for book in found:
                print(book)

    def add_new_book(self, title, author):
        book_id = len(self.books) + 1
        self.books.append(Book(book_id, title, author))
        self.save_data()
        print(f"Book '{title}' added successfully!")

    # ----------------- MEMBER FUNCTIONS -----------------
    def display_all_members(self):
        if not self.members:
            print("No registered members.")
        else:
            for member in self.members:
                print(member)

    def register_member(self, member_id, name):
        if self.find_member(member_id):
            print("Member ID already exists!")
            return
        self.members.append(Member(member_id, name))
        self.save_data()
        print(f"Member '{name}' registered successfully!")

    def borrow_book(self, member_id, book_id):
        member = self.find_member(member_id)
        book = self.find_book(book_id)

        if not member or not book:
            print("Invalid member ID or book ID.")
            return
        if not book.available:
            print("Book is already borrowed.")
            return

        book.available = False
        member.borrowed_books.append(book)
        self.save_data()
        print(f"{member.name} borrowed '{book.title}' successfully.")

    def return_book(self, member_id, book_id):
        member = self.find_member(member_id)
        book = self.find_book(book_id)

        if not member or not book:
            print("Invalid member ID or book ID.")
            return
        if book not in member.borrowed_books:
            print("This book was not borrowed by this member.")
            return

        book.available = True
        member.borrowed_books.remove(book)
        self.save_data()
        print(f"'{book.title}' returned successfully.")

    def view_member_borrowed_books(self, member_id):
        member = self.find_member(member_id)
        if not member:
            print("Invalid member ID.")
            return
        if not member.borrowed_books:
            print(f"{member.name} has no borrowed books.")
        else:
            print(f"{member.name}'s Borrowed Books:")
            for book in member.borrowed_books:
                print(book)

    # ----------------- HELPER FUNCTIONS -----------------
    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def find_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None

    def library_report(self):
        total_books = len(self.books)
        available = len([b for b in self.books if b.available])
        borrowed = total_books - available
        print(f"\n===== Library Report =====")
        print(f"Total Books: {total_books}")
        print(f"Available Books: {available}")
        print(f"Borrowed Books: {borrowed}")
        print(f"Total Members: {len(self.members)}")
        print("===========================\n")


# ==============================
# MAIN PROGRAM LOOP
# ==============================

library = Library()

while True:
    print("\n" + "=" * 50)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Display All Books")
    print("2. Display Available Books")
    print("3. Display All Members")
    print("4. Search Books")
    print("5. Borrow a Book")
    print("6. Return a Book")
    print("7. View Member's Borrowed Books")
    print("8. View Overdue Books (Coming soon)")
    print("9. Library Report")
    print("10. Add New Book")
    print("11. Register New Member")
    print("0. Exit")
    print("=" * 50)

    choice = input("Enter your choice (0-11): ")

    if choice == "1":
        library.display_all_books()
    elif choice == "2":
        library.display_available_books()
    elif choice == "3":
        library.display_all_members()
    elif choice == "4":
        keyword = input("Enter book title to search: ")
        library.search_books(keyword)
    elif choice == "5":
        member_id = int(input("Enter member ID: "))
        book_id = int(input("Enter book ID: "))
        library.borrow_book(member_id, book_id)
    elif choice == "6":
        member_id = int(input("Enter member ID: "))
        book_id = int(input("Enter book ID: "))
        library.return_book(member_id, book_id)
    elif choice == "7":
        member_id = int(input("Enter member ID: "))
        library.view_member_borrowed_books(member_id)
    elif choice == "8":
        print("Overdue books feature coming soon...")
    elif choice == "9":
        library.library_report()
    elif choice == "10":
        title = input("Enter book title: ")
        author = input("Enter book author: ")
        library.add_new_book(title, author)
    elif choice == "11":
        member_id = int(input("Enter member ID: "))
        name = input("Enter member name: ")
        library.register_member(member_id, name)
    elif choice == "0":
        print("Exiting Library Management System... Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
