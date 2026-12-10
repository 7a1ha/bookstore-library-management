from database import db_connection

ADVANCED_FIELDS = {
    "1": "title",
    "2": "author",
    "3": "genre",
    "4": "isbn",
}


def run_query(query, params):
    conn = db_connection()
    if conn is None:
        print("Database connection failed.")
        return []

    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()

    cursor.close()
    conn.close()
    return rows


def search_all(keyword):
    query = (
        "SELECT book_id, title, author, genre, available_copies "
        "FROM Books "
        "WHERE title LIKE %s OR author LIKE %s OR genre LIKE %s "
        "ORDER BY title"
    )
    pattern = "%" + keyword + "%"
    return run_query(query, (pattern, pattern, pattern))


def search_by_field(keyword, field):
    if field not in ADVANCED_FIELDS.values():
        raise ValueError("Invalid search field")

    query = (
        "SELECT book_id, title, author, genre, available_copies "
        "FROM Books "
        "WHERE " + field + " LIKE %s "
        "ORDER BY title"
    )
    pattern = "%" + keyword + "%"
    return run_query(query, (pattern,))


def print_books(rows):
    if not rows:
        print("No books found.")
        return
    for book_id, title, author, genre, available in rows:
        print(f"[{book_id}] {title} by {author} ({genre}) - {available} available")


def quick_search():
    keyword = input("Search books: ").strip()
    if keyword == "":
        print("Search cancelled.")
        return
    print_books(search_all(keyword))


def advanced_search():
    while True:
        print("\n--- Advanced Search ---")
        print("Search by:")
        print("  1. Title")
        print("  2. Author")
        print("  3. Genre")
        print("  4. ISBN")
        print("  0. Back to main menu")
        choice = input("Choose an option: ").strip()

        if choice == "0":
            return
        if choice not in ADVANCED_FIELDS:
            print("Invalid choice, try again.")
            continue

        field = ADVANCED_FIELDS[choice]
        keyword = input("Enter " + field + ": ").strip()
        if keyword == "":
            print("Search cancelled.")
            continue
        print_books(search_by_field(keyword, field))
