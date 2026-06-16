books = []

# Add Book
def add_book():
    book = input("Enter Book Name: ")
    books.append(book)
    print("Book added successfully!")

# Display Books
def display_books():
    if len(books) == 0:
        print("No books available.")
    else:
        print("\nAvailable Books:")
        for i in range(len(books)):
            print(i + 1, ".", books[i])

# Search Book
def search_book():
    book = input("Enter book name to search: ")

    if book in books:
        print("Book found!")
    else:
        print("Book not found!")

# Delete Book
def delete_book():
    book = input("Enter book name to delete: ")

    if book in books:
        books.remove(book)
        print("Book deleted successfully!")
    else:
        print("Book not found!")

# Main Menu
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        display_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        delete_book()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")