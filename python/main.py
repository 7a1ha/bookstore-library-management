from modules import books


def main():
    while True:
        print("\n=== Library Management System ===")
        print("1. Search books")
        print("2. Advanced search")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            books.quick_search()
        elif choice == "2":
            books.advanced_search()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
