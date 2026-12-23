from database import run_change, run_query

MEMBERSHIP_TYPES = {
    "1": "Standard",
    "2": "Premium",
    "3": "Student",
}


def add_member(full_name, email, phone, membership_type):
    query = (
        "INSERT INTO Members (full_name, email, phone, membership_type, join_date) "
        "VALUES (%s, %s, %s, %s, CURDATE())"
    )
    return run_change(query, (full_name, email, phone, membership_type))


def email_exists(email):
    rows = run_query("SELECT member_id FROM Members WHERE email = %s", (email,))
    return len(rows) > 0


def get_member_id(email):
    rows = run_query("SELECT member_id FROM Members WHERE email = %s", (email,))
    if len(rows) == 0:
        return None
    return rows[0][0]


def find_member_by_id(member_id):
    query = (
        "SELECT member_id, full_name, email, phone, membership_type, join_date "
        "FROM Members WHERE member_id = %s"
    )
    return run_query(query, (member_id,))


def search_members(keyword):
    query = (
        "SELECT member_id, full_name, email, phone, membership_type, join_date "
        "FROM Members "
        "WHERE full_name LIKE %s OR email LIKE %s "
        "ORDER BY full_name"
    )
    pattern = "%" + keyword + "%"
    return run_query(query, (pattern, pattern))


def print_members(rows):
    if not rows:
        print("No members found.")
        return
    for member_id, name, email, phone, membership_type, join_date in rows:
        if phone is None:
            phone = "-"
        print(
            f"[{member_id}] {name} | {email} | {phone} | {membership_type} | joined {join_date}"
        )


# menu


def register_member():
    print("\n--- Register a Member ---")
    full_name = input("Full name: ").strip()
    if full_name == "":
        print("Registration cancelled.")
        return

    email = input("Email: ").strip()
    if "@" not in email:
        print("Please enter a valid email address. Registration cancelled.")
        return
    if email_exists(email):
        print("A member with that email already exists.")
        return

    phone = input("Phone (press Enter to skip): ").strip()
    if phone == "":
        phone = None

    print("Membership type:")
    print("  1. Standard")
    print("  2. Premium")
    print("  3. Student")
    choice = input("Choose 1-3 (press Enter for Standard): ").strip()
    if choice == "":
        choice = "1"
    if choice not in MEMBERSHIP_TYPES:
        print("Invalid choice. Registration cancelled.")
        return

    if add_member(full_name, email, phone, MEMBERSHIP_TYPES[choice]):
        member_id = get_member_id(email)
        print(f"Member registered. Their member ID is {member_id}.")
    else:
        print("Could not register the member.")


def find_member():
    text = input("Enter member ID, name or email: ").strip()
    if text == "":
        print("Search cancelled.")
        return

    if text.isdigit():
        print_members(find_member_by_id(int(text)))
    else:
        print_members(search_members(text))
