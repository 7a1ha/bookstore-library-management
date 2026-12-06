USE library_db;

SELECT (SELECT COUNT(*) FROM Books)        AS books,
       (SELECT COUNT(*) FROM Members)      AS members,
       (SELECT COUNT(*) FROM Issued_Books) AS issues;

SELECT b.title, m.full_name, ib.due_date
FROM Issued_Books ib
LEFT JOIN Books   b ON ib.book_id   = b.book_id
LEFT JOIN Members m ON ib.member_id = m.member_id
WHERE ib.return_date IS NULL;

SELECT b.title, m.full_name,
       DATEDIFF(CURDATE(), ib.due_date)      AS days_overdue,
       DATEDIFF(CURDATE(), ib.due_date) * 10 AS fine_due
FROM Issued_Books ib
JOIN Books   b ON ib.book_id   = b.book_id
JOIN Members m ON ib.member_id = m.member_id
WHERE ib.return_date IS NULL AND ib.due_date < CURDATE();

SELECT b.genre, COUNT(*) AS times_borrowed
FROM Issued_Books ib
JOIN Books b ON ib.book_id = b.book_id
GROUP BY b.genre
ORDER BY times_borrowed DESC;

SELECT book_id, title, author, genre, available_copies
FROM Books
WHERE title LIKE '%Harry%' OR author LIKE '%Harry%';