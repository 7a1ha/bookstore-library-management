from modules import books, members, transactions


def main():
    while True:
        print("============================================================")
        print("\n=== Library Management System ===")
        print("\n BOOKS")
        print("  1. Search books")
        print("  2. Advanced search")
        print("\n MEMBERS")
        print("  3. Register a member")
        print("  4. Find a member")
        print("\n BORROWING")
        print("  5. Issue a book")
        print("  6. Return a book")
        print("\n  0. Exit")
        choice = input("\n Choose an option: ").strip()

        if choice == "1":
            books.quick_search()
        elif choice == "2":
            books.advanced_search()
        elif choice == "3":
            members.register_member()
        elif choice == "4":
            members.find_member()
        elif choice == "5":
            transactions.issue_a_book()
        elif choice == "6":
            transactions.return_a_book()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
