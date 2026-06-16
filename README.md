# Campus Library Manager

**Course:** WAP/IYU 228 Workplace Application II

A small command line program for managing a campus library. It keeps track of
books, members (students and staff), and the loans between them. You can add and
search records, borrow and return books, and see what is currently out on loan.

## Why I chose this project

A library is something everyone on campus already understands, so it was easy to
think about what the program actually needs to do. At the same time it touches
all the parts I wanted to practice: storing data in tables, linking those tables
together, and writing the logic that keeps everything consistent (for example,
not letting two people borrow the same book at once). It felt realistic without
turning into something too big to finish.

## Features

**Books**
- Add a book
- List all books
- Search by title, author, ISBN, or category
- Update a book
- Delete a book (only if it is not currently borrowed)

**Members**
- Add a member
- List all members
- Search by name, email, or department
- Update a member
- Delete a member (only if they have no books out)

**Loans**
- Borrow a book (blocked if the book is already out)
- Return a book
- View active loans
- View the full loan history

When a book is borrowed it is marked as unavailable, and when it is returned it
becomes available again and the loan is marked as returned.

## Technologies used

- Python 3.11+
- SQLite through the `sqlite3` standard library module
- pytest for the tests

No external frameworks are used. Everything runs from the terminal.

## Database design

Three tables:

- **books** – the library catalogue, with an `available` flag that says whether
  a copy is currently on the shelf.
- **members** – the people who can borrow books.
- **loans** – one row per borrow event. It links a book to a member, stores when
  the book was borrowed and returned, and keeps a status of `borrowed` or
  `returned`.

`loans` connects `books` and `members` with foreign keys, which is the main
relationship in the system (a member can have many loans, and a book can appear
in many loans over time).

## Folder structure

```
campus-library-manager/
├── README.md
├── report.md
├── requirements.txt
├── .gitignore
├── data/
│   └── library.db        (created when you run the app)
├── sql/
│   ├── schema.sql
│   └── seed.sql
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── library_service.py
│   └── main.py
└── tests/
    ├── __init__.py
    └── test_library_service.py
```

## Setup

You need Python 3.11 or newer.

```
git clone https://github.com/primeoak/campus-library-manager.git
cd campus-library-manager

python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # macOS / Linux

pip install -r requirements.txt
```

## Running the app

```
python src/main.py
```

The first time you run it, the program builds the database in `data/library.db`
and loads some sample books, members, and loans so there is something to look at.

## Running the tests

```
python -m pytest
```

The tests use a temporary database, so they never touch the real `library.db`.

## Example workflow

1. Start the app with `python src/main.py`.
2. Go to **Books → List books** to see the catalogue.
3. Go to **Members → List members** to see who can borrow.
4. Go to **Loans → Borrow book**, enter a book id and a member id.
5. Check **Loans → Active loans** and you will see the new loan.
6. Go to **Loans → Return book**, enter the loan id, and the book is available
   again.

## GitHub / version control

I built the project locally with Git and committed it in small steps that follow
how it was actually built: project structure first, then the database files, then
the service logic, the command line interface, the tests, and finally the
documentation. The repository is hosted at:

https://github.com/primeoak/campus-library-manager

## What I learned

- How to design a few related tables and connect them with foreign keys.
- How to write CRUD operations with parameterized SQL so user input is handled
  safely.
- How to keep database code, business logic, and the user interface in separate
  files so each one stays small.
- How to write tests with pytest against a throwaway database.
- A clearer Git workflow, committing in logical steps instead of one big dump.

## Challenges faced

The trickiest part was keeping the `available` flag on a book and the `status` on
a loan in agreement. I solved it by always updating both in the same function so
they can't drift apart. Deciding what should block an action (deleting a borrowed
book, borrowing a book that is already out) also took some thought, and writing
tests for those cases helped me trust that the rules actually work.

## Future improvements

- Due dates and a simple overdue report.
- Allowing more than one copy of the same book.
- Basic login so only staff can delete records.
- Exporting reports to CSV.
"# campus-library-manager" 
