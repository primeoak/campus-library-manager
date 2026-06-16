INSERT INTO books (title, author, isbn, category, published_year, available) VALUES
    ('Clean Code', 'Robert C. Martin', '9780132350884', 'Programming', 2008, 1),
    ('Introduction to Algorithms', 'Thomas H. Cormen', '9780262033848', 'Computer Science', 2009, 0),
    ('The Pragmatic Programmer', 'Andrew Hunt', '9780201616224', 'Programming', 1999, 1),
    ('Database System Concepts', 'Abraham Silberschatz', '9780073523323', 'Databases', 2010, 0),
    ('Python Crash Course', 'Eric Matthes', '9781593279288', 'Programming', 2019, 1);

INSERT INTO members (full_name, email, department, phone) VALUES
    ('Lara Mansour', 'lara.mansour@campus.edu', 'Computer Science', '0791112233'),
    ('Omar Haddad', 'omar.haddad@campus.edu', 'Engineering', '0792223344'),
    ('Sara Khalil', 'sara.khalil@campus.edu', 'Information Systems', '0793334455'),
    ('Yousef Nasser', 'yousef.nasser@campus.edu', 'Computer Science', '0794445566');

INSERT INTO loans (book_id, member_id, borrowed_at, returned_at, status) VALUES
    (2, 1, '2026-06-10 09:30:00', NULL, 'borrowed'),
    (4, 3, '2026-06-12 14:00:00', NULL, 'borrowed');
