# Campus Library Manager – Final Project Report

## 1. Project Information

- **Project name:** Campus Library Manager
- **Course:** WAP/IYU 228 Workplace Application II
- **Student name:** Fadi Akili
- **Technology stack:** Python, SQLite, GitHub

## 2. Introduction

For my final project I built a Campus Library Manager. It is a command line
program that helps a small library keep track of its books, its members, and the
loans between them. The idea is simple and familiar: someone borrows a book, the
system records it, and later the book is returned. Behind that simple idea there
is enough work to practice the main skills from this course, especially working
with a database from Python.

I chose a library because it is easy to picture and easy to explain. Everyone
knows roughly how borrowing a book works, so I could spend my time on the
programming and the database instead of on understanding the problem.

## 3. Aim of the Project

The aim was to build a complete, working program that:

- stores its data in a real database instead of in memory,
- supports the normal create, read, update, and delete operations,
- enforces a few sensible rules (a borrowed book can't be borrowed again, and a
  book that is out can't be deleted),
- can be run and tested by someone else from the terminal.

More personally, the aim was to put Python, SQL, and Git together in one project
and end up with something I can actually explain and defend.

## 4. Technologies Used

- **Python 3.11+** for all of the program logic.
- **SQLite** as the database, accessed through the `sqlite3` module that comes
  with Python, so there was nothing extra to install for the database.
- **pytest** for automated tests.
- **Git and GitHub** for version control.

I kept the dependency list short on purpose. The only external package is pytest,
which is only needed for testing.

## 5. System Design

I split the program into three layers so each file has one job:

- **database.py** decides where the database file lives, opens connections, and
  builds the tables from the SQL files. It also loads the sample data the first
  time the program runs.
- **library_service.py** holds all of the logic: adding and searching books and
  members, and the rules around borrowing and returning. Every function here
  takes a database connection and does one clear task.
- **main.py** is the user interface. It only shows menus, reads input, and prints
  results. It calls the service layer for anything that touches data.

Keeping the interface separate from the logic made the program easier to test,
because the tests can call the service functions directly without going through
the menus.

## 6. Database Design

The database has three tables.

**books** stores the catalogue. Each book has a title, author, a unique ISBN, an
optional category and published year, and an `available` flag that is 1 when the
book is on the shelf and 0 when it is out.

**members** stores the people who can borrow. Each member has a name, a unique
email, and an optional department and phone number.

**loans** is the table that ties everything together. Each row is one borrow
event and stores the book, the member, the time it was borrowed, the time it was
returned (empty until then), and a status of `borrowed` or `returned`. The
`book_id` and `member_id` columns are foreign keys pointing at the other two
tables.

The important relationship is between loans and the other two tables: one member
can have many loans, and one book can appear in many loans over its lifetime.
This is a normal one-to-many relationship in both directions through the loans
table.

## 7. Main Features

- **Books:** add, list, search (by title, author, ISBN, or category), update, and
  delete. Deleting is refused if the book is currently borrowed.
- **Members:** add, list, search (by name, email, or department), update, and
  delete. Deleting is refused if the member still has a book out.
- **Loans:** borrow a book, return a book, list active loans, and view the full
  history. Borrowing is refused if the book is already out. Borrowing sets the
  book to unavailable, and returning sets it back to available and marks the loan
  as returned.

## 8. Testing Process

I wrote the tests with pytest. Each test runs against a temporary database
created with pytest's `tmp_path`, so the tests never touch the real
`data/library.db` and always start from a clean state.

The tests cover:

- creating the database tables,
- adding a book and a member,
- borrowing a book that is available,
- blocking a borrow when the book is already out,
- returning a book and checking it becomes available again,
- deleting a book, and blocking deletion of a borrowed book,
- searching for books.

Writing these tests was useful because they check the exact rules that are easy
to get wrong, like whether the `available` flag and the loan status stay in
agreement.

## 9. GitHub and Version Control Usage

I used Git from the start and committed in small, meaningful steps rather than one
large commit at the end. The history follows the order I actually built things:

1. Initial project structure
2. Database schema and seed data
3. Library service logic
4. Command line interface
5. Tests
6. README and final report

Working this way made it easy to see what changed at each stage. The project is
published as a public repository at
https://github.com/primeoak/campus-library-manager so it can be reviewed and
cloned.

## 10. Challenges Faced

The main challenge was keeping the data consistent. A book's `available` flag and
a loan's `status` describe the same fact from two sides, and if they ever
disagreed the program would be wrong. I handled this by always updating both in
the same function, so borrowing and returning each change the book and the loan
together.

The second challenge was deciding which actions to block and reporting those
cases cleanly. I chose to raise an error in the service layer and catch it in the
interface, so the user sees a clear message instead of a crash. Writing tests for
these situations gave me confidence that the rules hold.

## 11. What I Learned

- Designing a small set of related tables and connecting them with foreign keys.
- Writing CRUD operations in SQL and calling them from Python with parameterized
  queries, which keeps user input safe.
- Separating the database, the logic, and the interface so each part stays small
  and understandable.
- Writing automated tests against a temporary database.
- Using Git in a steady, step-by-step way instead of committing everything at
  once.

## 12. Conclusion

The Campus Library Manager does what I set out to build: it manages books,
members, and loans, keeps its data in a real database, and enforces the rules
that make borrowing make sense. More importantly, it brought together the core
ideas of this course — Python programming, SQL table design, CRUD operations,
database relationships, testing, and a proper GitHub workflow — in one project
that I understand fully and can explain. There is room to grow it with features
like due dates and multiple copies, but as it stands it is a complete and honest
piece of work.
