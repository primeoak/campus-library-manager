import sqlite3

from database import setup_database
import library_service as service


def ask(prompt):
    return input(prompt).strip()


def ask_int(prompt):
    value = input(prompt).strip()
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        print("Please enter a number.")
        return None


def ask_optional(prompt):
    value = input(prompt).strip()
    return value if value else None


def print_books(books):
    if not books:
        print("No books found.")
        return
    for b in books:
        status = "available" if b["available"] else "borrowed"
        year = b["published_year"] if b["published_year"] else "-"
        print(f"[{b['id']}] {b['title']} by {b['author']} | {b['category'] or '-'} "
              f"| {year} | ISBN {b['isbn']} | {status}")


def print_members(members):
    if not members:
        print("No members found.")
        return
    for m in members:
        print(f"[{m['id']}] {m['full_name']} | {m['email']} "
              f"| {m['department'] or '-'} | {m['phone'] or '-'}")


def add_book_flow(conn):
    title = ask("Title: ")
    author = ask("Author: ")
    isbn = ask("ISBN: ")
    if not title or not author or not isbn:
        print("Title, author and ISBN are required.")
        return
    category = ask_optional("Category (optional): ")
    year = ask_int("Published year (optional): ")
    try:
        book_id = service.add_book(conn, title, author, isbn, category, year)
        print(f"Book added with id {book_id}.")
    except sqlite3.IntegrityError:
        print("A book with that ISBN already exists.")


def update_book_flow(conn):
    book_id = ask_int("Book id to update: ")
    if book_id is None:
        return
    book = service.get_book(conn, book_id)
    if book is None:
        print("Book not found.")
        return
    print("Leave a field empty to keep the current value.")
    title = ask(f"Title [{book['title']}]: ") or book["title"]
    author = ask(f"Author [{book['author']}]: ") or book["author"]
    isbn = ask(f"ISBN [{book['isbn']}]: ") or book["isbn"]
    category = ask(f"Category [{book['category'] or '-'}]: ") or book["category"]
    year_in = ask(f"Published year [{book['published_year'] or '-'}]: ")
    year = int(year_in) if year_in.isdigit() else book["published_year"]
    try:
        service.update_book(conn, book_id, title, author, isbn, category, year)
        print("Book updated.")
    except sqlite3.IntegrityError:
        print("That ISBN belongs to another book.")


def delete_book_flow(conn):
    book_id = ask_int("Book id to delete: ")
    if book_id is None:
        return
    try:
        if service.delete_book(conn, book_id):
            print("Book deleted.")
        else:
            print("Book not found.")
    except ValueError as error:
        print(error)


def books_menu(conn):
    while True:
        print("\n--- Books ---")
        print("1. Add book")
        print("2. List books")
        print("3. Search books")
        print("4. Update book")
        print("5. Delete book")
        print("6. Back")
        choice = ask("Choose: ")

        if choice == "1":
            add_book_flow(conn)
        elif choice == "2":
            print_books(service.list_books(conn))
        elif choice == "3":
            term = ask("Search term: ")
            print_books(service.search_books(conn, term))
        elif choice == "4":
            update_book_flow(conn)
        elif choice == "5":
            delete_book_flow(conn)
        elif choice == "6":
            return
        else:
            print("Invalid choice.")


def add_member_flow(conn):
    full_name = ask("Full name: ")
    email = ask("Email: ")
    if not full_name or not email:
        print("Name and email are required.")
        return
    department = ask_optional("Department (optional): ")
    phone = ask_optional("Phone (optional): ")
    try:
        member_id = service.add_member(conn, full_name, email, department, phone)
        print(f"Member added with id {member_id}.")
    except sqlite3.IntegrityError:
        print("A member with that email already exists.")


def update_member_flow(conn):
    member_id = ask_int("Member id to update: ")
    if member_id is None:
        return
    member = service.get_member(conn, member_id)
    if member is None:
        print("Member not found.")
        return
    print("Leave a field empty to keep the current value.")
    full_name = ask(f"Full name [{member['full_name']}]: ") or member["full_name"]
    email = ask(f"Email [{member['email']}]: ") or member["email"]
    department = ask(f"Department [{member['department'] or '-'}]: ") or member["department"]
    phone = ask(f"Phone [{member['phone'] or '-'}]: ") or member["phone"]
    try:
        service.update_member(conn, member_id, full_name, email, department, phone)
        print("Member updated.")
    except sqlite3.IntegrityError:
        print("That email belongs to another member.")


def delete_member_flow(conn):
    member_id = ask_int("Member id to delete: ")
    if member_id is None:
        return
    try:
        if service.delete_member(conn, member_id):
            print("Member deleted.")
        else:
            print("Member not found.")
    except ValueError as error:
        print(error)


def members_menu(conn):
    while True:
        print("\n--- Members ---")
        print("1. Add member")
        print("2. List members")
        print("3. Search members")
        print("4. Update member")
        print("5. Delete member")
        print("6. Back")
        choice = ask("Choose: ")

        if choice == "1":
            add_member_flow(conn)
        elif choice == "2":
            print_members(service.list_members(conn))
        elif choice == "3":
            term = ask("Search term: ")
            print_members(service.search_members(conn, term))
        elif choice == "4":
            update_member_flow(conn)
        elif choice == "5":
            delete_member_flow(conn)
        elif choice == "6":
            return
        else:
            print("Invalid choice.")


def borrow_flow(conn):
    book_id = ask_int("Book id: ")
    member_id = ask_int("Member id: ")
    if book_id is None or member_id is None:
        return
    try:
        loan_id = service.borrow_book(conn, book_id, member_id)
        print(f"Book borrowed. Loan id {loan_id}.")
    except ValueError as error:
        print(error)


def return_flow(conn):
    loan_id = ask_int("Loan id: ")
    if loan_id is None:
        return
    try:
        service.return_book(conn, loan_id)
        print("Book returned.")
    except ValueError as error:
        print(error)


def print_active_loans(loans):
    if not loans:
        print("No active loans.")
        return
    for l in loans:
        print(f"Loan {l['loan_id']}: {l['book_title']} -> {l['member_name']} "
              f"(since {l['borrowed_at']})")


def print_loan_history(loans):
    if not loans:
        print("No loans yet.")
        return
    for l in loans:
        returned = l["returned_at"] if l["returned_at"] else "-"
        print(f"Loan {l['loan_id']}: {l['book_title']} -> {l['member_name']} "
              f"| borrowed {l['borrowed_at']} | returned {returned} | {l['status']}")


def loans_menu(conn):
    while True:
        print("\n--- Loans ---")
        print("1. Borrow book")
        print("2. Return book")
        print("3. Active loans")
        print("4. Loan history")
        print("5. Back")
        choice = ask("Choose: ")

        if choice == "1":
            borrow_flow(conn)
        elif choice == "2":
            return_flow(conn)
        elif choice == "3":
            print_active_loans(service.active_loans(conn))
        elif choice == "4":
            print_loan_history(service.loan_history(conn))
        elif choice == "5":
            return
        else:
            print("Invalid choice.")


def main():
    conn = setup_database(with_seed=True)
    print("Campus Library Manager")
    try:
        while True:
            print("\n=== Main Menu ===")
            print("1. Books")
            print("2. Members")
            print("3. Loans")
            print("4. Exit")
            choice = ask("Choose: ")

            if choice == "1":
                books_menu(conn)
            elif choice == "2":
                members_menu(conn)
            elif choice == "3":
                loans_menu(conn)
            elif choice == "4":
                print("Goodbye.")
                break
            else:
                print("Invalid choice.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
