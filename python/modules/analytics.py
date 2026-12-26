import matplotlib.pyplot as plt

from database import run_query


def get_unreturned_books():
    query = (
        "SELECT ib.issue_id, b.title, m.full_name, ib.issue_date, ib.due_date "
        "FROM Issued_Books ib "
        "LEFT JOIN Books b ON ib.book_id = b.book_id "
        "LEFT JOIN Members m ON ib.member_id = m.member_id "
        "WHERE ib.return_date IS NULL "
        "ORDER BY ib.due_date"
    )
    return run_query(query)


def get_genre_counts():
    query = (
        "SELECT b.genre, COUNT(*) AS times_borrowed "
        "FROM Issued_Books ib "
        "JOIN Books b ON ib.book_id = b.book_id "
        "GROUP BY b.genre "
        "ORDER BY times_borrowed DESC"
    )
    return run_query(query)


# menu


def show_unreturned_books():
    rows = get_unreturned_books()
    print("\n--- Unreturned Books ---")
    if not rows:
        print("All books have been returned.")
        return

    for issue_id, title, member_name, issue_date, due_date in rows:
        print(
            f"[Issue {issue_id}] {title} | {member_name} | issued {issue_date} | due {due_date}"
        )
    print(f"\nTotal books out: {len(rows)}")


def show_genre_chart():
    rows = get_genre_counts()
    if not rows:
        print("No borrowing records to chart yet.")
        return

    genres = []
    counts = []
    for genre, times_borrowed in rows:
        genres.append(genre)
        counts.append(times_borrowed)

    plt.figure(figsize=(9, 5))
    plt.bar(genres, counts, color="steelblue")
    plt.title("Books Borrowed per Genre")
    plt.xlabel("Genre")
    plt.ylabel("Number of books borrowed")
    plt.xticks(rotation=30, ha="right")
    plt.yticks(range(max(counts) + 1))
    plt.tight_layout()
    plt.show()
