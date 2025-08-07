class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available

    def __str__(self):
        status = "Available" if self.available else "Checked Out"
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn}) - {status}"

    def check_out(self):
        if self.available:
            self.available = False
            return True
        return False

    def check_in(self):
        if not self.available:
            self.available = True
            return True
        return False


class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.checked_out_books = []

    def __str__(self):
        return f"User: {self.name} (ID: {self.user_id}) - Books Checked Out: {len(self.checked_out_books)}"

    def check_out_book(self, book):
        if book.check_out():
            self.checked_out_books.append(book)
            return True
        return False

    def return_book(self, book):
        if book in self.checked_out_books and book.check_in():
            self.checked_out_books.remove(book)
            return True
        return False


class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        self.users.append(user)

    def find_book(self, isbn=None, title=None):
        for book in self.books:
            if isbn and book.isbn == isbn:
                return book
            if title and book.title.lower() == title.lower():
                return book
        return None

    def find_user(self, user_id):
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None

    def list_available_books(self):
        available = [book for book in self.books if book.available]
        return available

    def list_checked_out_books(self):
        checked_out = [book for book in self.books if not book.available]
        return checked_out

    def display_all_books(self):
        for book in self.books:
            print(book)

    def display_all_users(self):
        for user in self.users:
            print(user)

    # Interactive methods using OOP encapsulation:

    def add_book_interactive(self):
        title = input("Enter book title: ").strip()
        author = input("Enter book author: ").strip()
        isbn = input("Enter book ISBN: ").strip()
        if title and author and isbn:
            if self.find_book(isbn=isbn):
                print(f"A book with ISBN '{isbn}' already exists.")
            else:
                self.add_book(Book(title, author, isbn))
                print(f"Book '{title}' added successfully.")
        else:
            print("All fields are required.")

    def add_user_interactive(self):
        name = input("Enter user name: ").strip()
        user_id = input("Enter user ID: ").strip()
        if name and user_id:
            if self.find_user(user_id):
                print(f"A user with ID '{user_id}' already exists.")
            else:
                self.add_user(User(name, user_id))
                print(f"User '{name}' added successfully.")
        else:
            print("All fields are required.")

    def checkout_book_interactive(self):
        user_id = input("Enter user ID: ").strip()
        user = self.find_user(user_id)
        if not user:
            print("User not found.")
            return
        isbn = input("Enter ISBN of the book to check out: ").strip()
        book = self.find_book(isbn=isbn)
        if not book:
            print("Book not found.")
            return
        if user.check_out_book(book):
            print(f"Book '{book.title}' checked out to {user.name}.")
        else:
            print(f"Book '{book.title}' is currently not available.")

    def return_book_interactive(self):
        user_id = input("Enter user ID: ").strip()
        user = self.find_user(user_id)
        if not user:
            print("User not found.")
            return
        isbn = input("Enter ISBN of the book to return: ").strip()
        book = self.find_book(isbn=isbn)
        if not book:
            print("Book not found.")
            return
        if user.return_book(book):
            print(f"Book '{book.title}' returned by {user.name}.")
        else:
            print(f"{user.name} has not checked out this book.")

    def display_menu(self):
        print("\n=== Library Management System ===")
        print("1. Add a book")
        print("2. Add a user")
        print("3. Check out a book")
        print("4. Return a book")
        print("5. Display all books")
        print("6. Display all users")
        print("7. Exit")

    def run(self):
        while True:
            self.display_menu()
            choice = input("Select an option (1-7): ").strip()
            if choice == '1':
                self.add_book_interactive()
            elif choice == '2':
                self.add_user_interactive()
            elif choice == '3':
                self.checkout_book_interactive()
            elif choice == '4':
                self.return_book_interactive()
            elif choice == '5':
                print("\n=== All Books in Library ===")
                if self.books:
                    self.display_all_books()
                else:
                    print("No books in the library yet.")
            elif choice == '6':
                print("\n=== All Users ===")
                if self.users:
                    self.display_all_users()
                else:
                    print("No users registered yet.")
            elif choice == '7':
                print("Exiting the Library Management System. Goodbye!")
                break
            else:
                print("Invalid option. Please choose a number between 1 and 7.")


def main():
    library = Library()
    library.run()


if __name__ == "__main__":
    main()
