from modules import analytics, books, members, transactions


def main():
    while True:
        print()
        print("=" * 60)
        print("THE READING ROOM".center(60))
        print("Library Management System".center(60))
        print("=" * 60)
        print()
        print("  BOOKS")
        print("    1. Search books")
        print("    2. Advanced search")
        print()
        print("  MEMBERS")
        print("    3. Register a member")
        print("    4. Find a member")
        print()
        print("  BORROWING")
        print("    5. Issue a book")
        print("    6. Return a book")
        print()
        print("  REPORTS")
        print("    7. Unreturned books")
        print("    8. Borrowing chart")
        print()
        print("    0. Exit")
        print()
        print("-" * 60)
        choice = input("  Choose an option: ").strip()
        print("-" * 60)
        print()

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
        elif choice == "7":
            analytics.show_unreturned_books()
        elif choice == "8":
            analytics.show_genre_chart()
        elif choice == "0":
            print("  Goodbye!")
            print()
            break
        else:
            print("  Invalid choice, try again.")

        if choice != "2":
            input("\n  Press Enter to return to the menu...")


if __name__ == "__main__":
    main()
