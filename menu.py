from library_management import (
    add_member, list_members, update_member, delete_member,
    add_book, list_books, update_book_stock, delete_book, search_books,
    borrow_book, return_book,
    borrowed_books_by_member, overdue_books, most_borrowed_books
)

def menu():
    while True:
        print("\n===  Library Management System ===")
        print("1. Add Member")
        print("2. List Members")
        print("3. Update Member")
        print("4. Delete Member")
        print("5. Add Book")
        print("6. List Books")
        print("7. Search Books")
        print("8. Update Book Stock")
        print("9. Delete Book")
        print("10. Borrow Book")
        print("11. Return Book")
        print("12. Borrowed Books by Member")
        print("13. Overdue Books")
        print("14. Most Borrowed Books")
        print("15. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                name = input("Enter member name: ")
                email = input("Enter member email: ")
                print(add_member(name, email))

            elif choice == "2":
                members = list_members()
                for m in members:
                    print(m)

            elif choice == "3":
                member_id = int(input("Enter member ID: "))
                new_name = input("New name (leave blank to skip): ").strip() or None
                new_email = input("New email (leave blank to skip): ").strip() or None
                print(update_member(member_id, new_name, new_email))

            elif choice == "4":
                member_id = int(input("Enter member ID to delete: "))
                print(delete_member(member_id))

            elif choice == "5":
                title = input("Enter book title: ")
                author = input("Enter author: ")
                category = input("Enter category: ")
                stock = int(input("Enter stock: "))
                print(add_book(title, author, category, stock))

            elif choice == "6":
                books = list_books()
                for b in books:
                    print(b)

            elif choice == "7":
                keyword = input("Enter title keyword: ")
                print(search_books(keyword))

            elif choice == "8":
                book_id = int(input("Enter book ID: "))
                stock = int(input("Enter new stock: "))
                print(update_book_stock(book_id, stock))

            elif choice == "9":
                book_id = int(input("Enter book ID to delete: "))
                print(delete_book(book_id))

            elif choice == "10":
                member_id = int(input("Enter member ID: "))
                book_id = int(input("Enter book ID: "))
                print(borrow_book(member_id, book_id))

            elif choice == "11":
                record_id = int(input("Enter borrow record ID: "))
                print(return_book(record_id))

            elif choice == "12":
                member_id = int(input("Enter member ID: "))
                print(borrowed_books_by_member(member_id))

            elif choice == "13":
                print(overdue_books())

            elif choice == "14":
                print(most_borrowed_books())

            elif choice == "0":
                print("Exiting...")
                break

            else:
                print("Invalid choice. Try again.")

        except Exception as e:
            print(" Error:", e)


if __name__ == "__main__":
    menu()
