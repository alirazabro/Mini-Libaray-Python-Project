
# Mini Library Management System

# Made for Final Project Submission

# Book data
books = [
    {"id": 1, "name": "Python Basics", "author": "Guido", "available": True},
    {"id": 2, "name": "Computer Fundamentals", "author": "Charles", "available": True},
    {"id": 3, "name": "Data Structures", "author": "Mark", "available": True}
]

# Menu function
def show_menu():
    print("\n----- Mini Library Menu -----")
    print("1. View Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Exit")

# View books
def view_books():
    print("\nList of Books:")
    for book in books:
        status = "Available" if book["available"] else "Issued"
        print(book["id"], "-", book["name"], "|", book["author"], "|", status)

# Issue book
def issue_book():
    book_id = int(input("Enter Book ID to issue: "))
    for book in books:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                print("Book issued successfully!")
            else:
                print("Sorry, book already issued.")
            return
    print("Book not found!")

# Return book
def return_book():
    book_id = int(input("Enter Book ID to return: "))
    for book in books:
        if book["id"] == book_id:
            if not book["available"]:
                book["available"] = True
                print("Book returned successfully!")
            else:
                print("Book was not issued.")
            return
    print("Book not found!")

# Main program
while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        view_books()
    elif choice == "2":
        issue_book()
    elif choice == "3":
        return_book()
    elif choice == "4":
        print("Thank you for using Mini Library Management System!")
        break
    else:
        print("Invalid choice! Please try again.")

