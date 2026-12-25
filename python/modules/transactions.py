from datetime import date, timedelta

from database import run_query, run_transaction
from modules import books, members

LOAN_DAYS = 14
FINE_PER_DAY = 10
MAX_LOANS = 3


def count_active_loans(member_id):
    query = (
        "SELECT COUNT(*) FROM Issued_Books WHERE member_id = %s AND return_date IS NULL"
    )
    rows = run_query(query, (member_id,))
    if len(rows) == 0:
        return 0
    return rows[0][0]


def calculate_fine(due_date, return_date, price):
    days_late = (return_date - due_date).days

    if days_late <= 0:
        return 0

    fine = days_late * FINE_PER_DAY
    if price is not None and fine > price:
        fine = price
    return fine


def issue_book(book_id, member_id):
    insert_loan = (
        "INSERT INTO Issued_Books (book_id, member_id, issue_date, due_date) "
        "VALUES (%s, %s, CURDATE(), DATE_ADD(CURDATE(), INTERVAL %s DAY))"
    )
    reduce_copies = (
        "UPDATE Books SET available_copies = available_copies - 1 WHERE book_id = %s"
    )
    statements = [
        (insert_loan, (book_id, member_id, LOAN_DAYS)),
        (reduce_copies, (book_id,)),
    ]
    return run_transaction(statements)


def get_member_loans(member_id):
    query = (
        "SELECT ib.issue_id, ib.book_id, b.title, ib.issue_date, ib.due_date, b.price "
        "FROM Issued_Books ib "
        "JOIN Books b ON ib.book_id = b.book_id "
        "WHERE ib.member_id = %s AND ib.return_date IS NULL "
        "ORDER BY ib.due_date"
    )
    return run_query(query, (member_id,))


def return_book(issue_id, book_id, fine):
    mark_returned = (
        "UPDATE Issued_Books SET return_date = CURDATE(), fine_amount = %s "
        "WHERE issue_id = %s"
    )
    add_copy_back = (
        "UPDATE Books SET available_copies = available_copies + 1 WHERE book_id = %s"
    )
    statements = [
        (mark_returned, (fine, issue_id)),
        (add_copy_back, (book_id,)),
    ]
    return run_transaction(statements)


def print_loans(rows):
    today = date.today()
    for issue_id, _, title, issue_date, due_date, price in rows:
        fine = calculate_fine(due_date, today, price)
        if fine > 0:
            status = f"OVERDUE - fine so far Rs. {fine:.2f}"
        else:
            status = "on time"
        print(
            f"[Issue {issue_id}] {title} | issued {issue_date} | due {due_date} | {status}"
        )


# menu


def ask_number(prompt):
    text = input(prompt).strip()
    if text.isdigit():
        return int(text)
    return None


def issue_a_book():
    print("\n--- Issue a Book ---")
    book_id = ask_number("Book ID: ")
    if book_id is None:
        print("Cancelled.")
        return
    member_id = ask_number("Member ID: ")
    if member_id is None:
        print("Cancelled.")
        return

    book = books.get_book(book_id)
    if book is None:
        print("There is no book with that ID.")
        return
    _, title, _, _, _, available = book
    if available < 1:
        print(f'No copies of "{title}" are available right now.')
        return

    member_rows = members.find_member_by_id(member_id)
    if len(member_rows) == 0:
        print("There is no member with that ID.")
        return
    member_name = member_rows[0][1]

    if count_active_loans(member_id) >= MAX_LOANS:
        print(f"{member_name} already has {MAX_LOANS} books out. Return one first.")
        return

    due = date.today() + timedelta(days=LOAN_DAYS)
    answer = (
        input(f'Issue "{title}" to {member_name}, due {due}? (y/n): ').strip().lower()
    )
    if answer != "y":
        print("Issue cancelled.")
        return

    if issue_book(book_id, member_id):
        print(f'Done. "{title}" is due back on {due}.')
    else:
        print("Could not issue the book.")


def return_a_book():
    print("\n--- Return a Book ---")
    member_id = ask_number("Member ID: ")
    if member_id is None:
        print("Cancelled.")
        return

    member_rows = members.find_member_by_id(member_id)
    if len(member_rows) == 0:
        print("There is no member with that ID.")
        return
    member_name = member_rows[0][1]

    loans = get_member_loans(member_id)
    if len(loans) == 0:
        print(f"{member_name} has no books to return.")
        return

    print(f"\nBooks currently borrowed by {member_name}:")
    print_loans(loans)

    issue_id = ask_number("Enter the Issue number to return: ")
    if issue_id is None:
        print("Cancelled.")
        return

    chosen = None
    for loan in loans:
        if loan[0] == issue_id:
            chosen = loan
    if chosen is None:
        print("That Issue number is not in the list above.")
        return

    issue_id, book_id, title, _, due_date, price = chosen
    today = date.today()
    fine = calculate_fine(due_date, today, price)
    if fine > 0:
        days_late = (today - due_date).days
        print(f'"{title}" is {days_late} days late. Fine: Rs. {fine:.2f}')

    answer = input(f'Return "{title}"? (y/n): ').strip().lower()
    if answer != "y":
        print("Return cancelled.")
        return

    if return_book(issue_id, book_id, fine):
        print("Book returned.")
        if fine > 0:
            print(f"Please collect the fine of Rs. {fine:.2f}.")
    else:
        print("Could not return the book.")
