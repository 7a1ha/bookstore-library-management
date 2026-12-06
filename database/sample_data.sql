USE library_db;

DELETE FROM Issued_Books;
DELETE FROM Members;
DELETE FROM Books;
ALTER TABLE Issued_Books AUTO_INCREMENT = 1;
ALTER TABLE Members      AUTO_INCREMENT = 1;
ALTER TABLE Books        AUTO_INCREMENT = 1;

INSERT INTO Books (title, author, isbn, genre, price, total_copies, available_copies) VALUES
('To Kill a Mockingbird',                    'Harper Lee',          '9780000000011', 'Fiction',         1100.00, 3, 3),
('1984',                                      'George Orwell',       '9780000000028', 'Fiction',          950.00, 4, 3),
('Dune',                                      'Frank Herbert',       '9780000000035', 'Science Fiction', 1500.00, 2, 1),
('The Hobbit',                                'J.R.R. Tolkien',      '9780000000042', 'Fantasy',         1300.00, 3, 3),
('Murder on the Orient Express',              'Agatha Christie',     '9780000000059', 'Mystery',          900.00, 2, 1),
('Sapiens',                                   'Yuval Noah Harari',   '9780000000066', 'Non-Fiction',     1800.00, 3, 3),
('Clean Code',                                'Robert C. Martin',    '9780000000073', 'Technology',      3200.00, 2, 2),
('The Pragmatic Programmer',                  'Andrew Hunt',         '9780000000080', 'Technology',      3500.00, 1, 0),
('A Brief History of Time',                   'Stephen Hawking',     '9780000000097', 'Science',         1400.00, 2, 1),
('Atomic Habits',                             'James Clear',         '9780000000103', 'Self-Help',       1600.00, 3, 3),
('The Diary of a Young Girl',                 'Anne Frank',          '9780000000110', 'Biography',        800.00, 2, 2),
('Harry Potter and the Philosopher''s Stone', 'J.K. Rowling',        '9780000000127', 'Fantasy',         1700.00, 4, 3);

INSERT INTO Members (full_name, email, phone, membership_type, join_date) VALUES
('Ayesha Khan',  'ayesha.khan@example.com',  '0300-1234567', 'Premium',  '2026-01-10'),
('Bilal Ahmed',  'bilal.ahmed@example.com',  '0321-2345678', 'Standard', '2026-02-14'),
('Sara Malik',   'sara.malik@example.com',   '0333-3456789', 'Standard', '2026-03-03'),
('Hamza Raza',   'hamza.raza@example.com',   '0345-4567890', 'Premium',  '2026-04-21'),
('Zainab Ali',   'zainab.ali@example.com',   '0301-5678901', 'Student',  '2026-05-30'),
('Usman Sheikh', 'usman.sheikh@example.com', '0312-6789012', 'Standard', '2026-09-12');

INSERT INTO Issued_Books (book_id, member_id, issue_date, due_date, return_date, fine_amount) VALUES
( 1, 1, '2026-10-01', '2026-10-15', '2026-10-12',  0.00),
( 2, 2, '2026-10-05', '2026-10-19', '2026-10-18',  0.00),
( 3, 3, '2026-10-10', '2026-10-24', '2026-10-22',  0.00),
( 6, 4, '2026-10-15', '2026-10-29', '2026-10-28',  0.00),
( 4, 5, '2026-10-20', '2026-11-03', '2026-11-08', 50.00),
( 7, 1, '2026-10-25', '2026-11-08', '2026-11-15', 70.00),
(10, 2, '2026-11-01', '2026-11-15', '2026-11-20', 50.00),
(12, 6, '2026-11-28', '2026-12-12', NULL,          0.00),
( 5, 3, '2026-11-30', '2026-12-14', NULL,          0.00),
( 9, 4, '2026-12-02', '2026-12-16', NULL,          0.00),
( 2, 5, '2026-11-10', '2026-11-24', NULL,          0.00),
( 8, 2, '2026-11-15', '2026-11-29', NULL,          0.00),
( 3, 6, '2026-11-05', '2026-11-19', NULL,          0.00),
(12, 1, '2026-09-20', '2026-10-04', '2026-10-03',  0.00),
(11, 3, '2026-11-12', '2026-11-26', '2026-11-25',  0.00),
( 1, 4, '2026-11-18', '2026-12-02', '2026-12-01',  0.00),
( 6, 5, '2026-11-20', '2026-12-04', '2026-12-03',  0.00),
(10, 6, '2026-11-22', '2026-12-06', '2026-12-05',  0.00);