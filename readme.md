Library Management System
A simple command-line Library Management System implemented in Python using Object-Oriented Programming (OOP) concepts. It allows users to add books and users, check out and return books, and display the current state of the library.

Features
Add new books with title, author, and ISBN.

Register new users with a name and user ID.

Check out available books to users.

Return checked-out books.

List all books and their availability status.

List all registered users and the number of books they have checked out.

Interactive menu-driven interface.

Encapsulated logic using OOP principles for clean and extendable code.

Requirements
Python 3.6 or higher

How to Run
Clone or download the script.

Run the script in your terminal or command prompt:

bash
python your_script_name.py
Follow the on-screen prompts to interact with the system.

Usage Overview
When you run the script, you will see a menu with options:

text
=== Library Management System ===
1. Add a book
2. Add a user
3. Check out a book
4. Return a book
5. Display all books
6. Display all users
7. Exit
Add a book: Enter book details (title, author, ISBN).

Add a user: Enter user’s name and user ID.

Check out a book: Provide a user ID and the ISBN of the book to check out.

Return a book: Provide a user ID and the ISBN of the book to return.

Display all books: Lists all books with availability status.

Display all users: Lists all users and how many books they have checked out.

Exit: Quit the program.

Code Structure
Book class: Represents a book with details and availability status.

User class: Represents a user with an ID and their checked out books.

Library class: Manages collections of books and users; contains all interactive methods and the main loop.

The main() function simply creates a Library instance and begins user interaction.

Example
Adding a book, user, checking out a book, and displaying current status:

text
=== Library Management System ===
1. Add a book
2. Add a user
3. Check out a book
4. Return a book
5. Display all books
6. Display all users
7. Exit
Select an option (1-7): 1
Enter book title: The Great Gatsby
Enter book author: F. Scott Fitzgerald
Enter book ISBN: 9780743273565
Book 'The Great Gatsby' added successfully.

Select an option (1-7): 2
Enter user name: Alice Johnson
Enter user ID: U1001
User 'Alice Johnson' added successfully.

Select an option (1-7): 3
Enter user ID: U1001
Enter ISBN of the book to check out: 9780743273565
Book 'The Great Gatsby' checked out to Alice Johnson.

Select an option (1-7): 5

=== All Books in Library ===
'The Great Gatsby' by F. Scott Fitzgerald (ISBN: 9780743273565) - Checked Out

Select an option (1-7): 7
Exiting the Library Management System. Goodbye!
Notes
ISBN and user IDs must be unique.

The system does not persist data after the program exits. You can extend it to save/load data if needed.

Input validation is basic, so enter valid data as prompted.

License
This project is open for modification and personal use.