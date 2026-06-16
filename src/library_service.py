import sqlite3
from datetime import datetime


def _now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def add_book(conn, title, author, isbn, category=None, published_year=None):
    cur = conn.execute(
        """
        INSERT INTO books (title, author, isbn, category, published_year)
        VALUES (?, ?, ?, ?, ?)
        """,
        (title, author, isbn, category, published_year),
    )
    conn.commit()
    return cur.lastrowid


def list_books(conn):
    return conn.execute("SELECT * FROM books ORDER BY title").fetchall()


def search_books(conn, term):
    like = f"%{term}%"
    return conn.execute(
        """
        SELECT * FROM books
        WHERE title LIKE ?
           OR author LIKE ?
           OR isbn LIKE ?
           OR category LIKE ?
        ORDER BY title
        """,
        (like, like, like, like),
    ).fetchall()


def get_book(conn, book_id):
    return conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()


def update_book(conn, book_id, title, author, isbn, category=None, published_year=None):
    cur = conn.execute(
        """
        UPDATE books
        SET title = ?, author = ?, isbn = ?, category = ?, published_year = ?
        WHERE id = ?
        """,
        (title, author, isbn, category, published_year, book_id),
    )
    conn.commit()
    return cur.rowcount > 0


def delete_book(conn, book_id):
    active = conn.execute(
        "SELECT COUNT(*) FROM loans WHERE book_id = ? AND status = 'borrowed'",
        (book_id,),
    ).fetchone()[0]
    if active > 0:
        raise ValueError("Cannot delete a book that is currently borrowed.")

    cur = conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    return cur.rowcount > 0


def add_member(conn, full_name, email, department=None, phone=None):
    cur = conn.execute(
        """
        INSERT INTO members (full_name, email, department, phone)
        VALUES (?, ?, ?, ?)
        """,
        (full_name, email, department, phone),
    )
    conn.commit()
    return cur.lastrowid


def list_members(conn):
    return conn.execute("SELECT * FROM members ORDER BY full_name").fetchall()


def search_members(conn, term):
    like = f"%{term}%"
    return conn.execute(
        """
        SELECT * FROM members
        WHERE full_name LIKE ?
           OR email LIKE ?
           OR department LIKE ?
        ORDER BY full_name
        """,
        (like, like, like),
    ).fetchall()


def get_member(conn, member_id):
    return conn.execute("SELECT * FROM members WHERE id = ?", (member_id,)).fetchone()


def update_member(conn, member_id, full_name, email, department=None, phone=None):
    cur = conn.execute(
        """
        UPDATE members
        SET full_name = ?, email = ?, department = ?, phone = ?
        WHERE id = ?
        """,
        (full_name, email, department, phone, member_id),
    )
    conn.commit()
    return cur.rowcount > 0


def delete_member(conn, member_id):
    active = conn.execute(
        "SELECT COUNT(*) FROM loans WHERE member_id = ? AND status = 'borrowed'",
        (member_id,),
    ).fetchone()[0]
    if active > 0:
        raise ValueError("Cannot delete a member who has borrowed books.")

    cur = conn.execute("DELETE FROM members WHERE id = ?", (member_id,))
    conn.commit()
    return cur.rowcount > 0


def borrow_book(conn, book_id, member_id):
    book = get_book(conn, book_id)
    if book is None:
        raise ValueError("Book not found.")

    member = get_member(conn, member_id)
    if member is None:
        raise ValueError("Member not found.")

    if book["available"] == 0:
        raise ValueError("This book is already borrowed.")

    cur = conn.execute(
        """
        INSERT INTO loans (book_id, member_id, borrowed_at, status)
        VALUES (?, ?, ?, 'borrowed')
        """,
        (book_id, member_id, _now()),
    )
    conn.execute("UPDATE books SET available = 0 WHERE id = ?", (book_id,))
    conn.commit()
    return cur.lastrowid


def return_book(conn, loan_id):
    loan = conn.execute("SELECT * FROM loans WHERE id = ?", (loan_id,)).fetchone()
    if loan is None:
        raise ValueError("Loan not found.")
    if loan["status"] == "returned":
        raise ValueError("This loan has already been returned.")

    conn.execute(
        "UPDATE loans SET status = 'returned', returned_at = ? WHERE id = ?",
        (_now(), loan_id),
    )
    conn.execute("UPDATE books SET available = 1 WHERE id = ?", (loan["book_id"],))
    conn.commit()
    return True


def active_loans(conn):
    return conn.execute(
        """
        SELECT loans.id          AS loan_id,
               books.title       AS book_title,
               members.full_name AS member_name,
               loans.borrowed_at
        FROM loans
        JOIN books   ON books.id   = loans.book_id
        JOIN members ON members.id = loans.member_id
        WHERE loans.status = 'borrowed'
        ORDER BY loans.borrowed_at
        """
    ).fetchall()


def loan_history(conn):
    return conn.execute(
        """
        SELECT loans.id          AS loan_id,
               books.title       AS book_title,
               members.full_name AS member_name,
               loans.borrowed_at,
               loans.returned_at,
               loans.status
        FROM loans
        JOIN books   ON books.id   = loans.book_id
        JOIN members ON members.id = loans.member_id
        ORDER BY loans.borrowed_at DESC
        """
    ).fetchall()
