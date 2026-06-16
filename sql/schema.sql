PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS books (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    title          TEXT    NOT NULL,
    author         TEXT    NOT NULL,
    isbn           TEXT    UNIQUE NOT NULL,
    category       TEXT,
    published_year INTEGER,
    available      INTEGER DEFAULT 1
);

CREATE TABLE IF NOT EXISTS members (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name  TEXT    NOT NULL,
    email      TEXT    UNIQUE NOT NULL,
    department TEXT,
    phone      TEXT
);

CREATE TABLE IF NOT EXISTS loans (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id     INTEGER NOT NULL,
    member_id   INTEGER NOT NULL,
    borrowed_at TEXT    NOT NULL,
    returned_at TEXT,
    status      TEXT    DEFAULT 'borrowed',
    FOREIGN KEY (book_id)   REFERENCES books(id),
    FOREIGN KEY (member_id) REFERENCES members(id)
);
