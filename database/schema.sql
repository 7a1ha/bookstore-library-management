-- Bookstore & Library Inventory Management System

CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

DROP TABLE IF EXISTS Issued_Books;
DROP TABLE IF EXISTS Members;
DROP TABLE IF EXISTS Books;

-- Table: Books

CREATE TABLE Books (
    book_id          INT           NOT NULL AUTO_INCREMENT,
    title            VARCHAR(150)  NOT NULL,
    author           VARCHAR(100)  NOT NULL,
    isbn             VARCHAR(20)   UNIQUE,
    genre            VARCHAR(50)   NOT NULL,
    price            DECIMAL(8,2),
    total_copies     INT           NOT NULL DEFAULT 1,
    available_copies INT           NOT NULL DEFAULT 1,
    PRIMARY KEY (book_id),
    CONSTRAINT chk_books_price     CHECK (price IS NULL OR price >= 0),
    CONSTRAINT chk_books_total     CHECK (total_copies >= 0),
    CONSTRAINT chk_books_available CHECK (available_copies >= 0 AND available_copies <= total_copies)
);

-- Table: Members

CREATE TABLE Members (
    member_id       INT           NOT NULL AUTO_INCREMENT,
    full_name       VARCHAR(100)  NOT NULL,
    email           VARCHAR(100)  NOT NULL UNIQUE,
    phone           VARCHAR(20),
    membership_type VARCHAR(20)   NOT NULL DEFAULT 'Standard',
    join_date       DATE          NOT NULL,
    PRIMARY KEY (member_id)
);

-- Table: Issued_Books

CREATE TABLE Issued_Books (
    issue_id     INT           NOT NULL AUTO_INCREMENT,
    book_id      INT           NOT NULL,
    member_id    INT           NOT NULL,
    issue_date   DATE          NOT NULL,
    due_date     DATE          NOT NULL,
    return_date  DATE          NULL,
    fine_amount  DECIMAL(8,2)  NOT NULL DEFAULT 0.00,
    PRIMARY KEY (issue_id),
    CONSTRAINT fk_issued_book
        FOREIGN KEY (book_id)   REFERENCES Books(book_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_issued_member
        FOREIGN KEY (member_id) REFERENCES Members(member_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_issued_dates CHECK (due_date >= issue_date),
    CONSTRAINT chk_issued_fine  CHECK (fine_amount >= 0)
);

CREATE INDEX idx_books_genre    ON Books(genre);
CREATE INDEX idx_books_title    ON Books(title);
CREATE INDEX idx_issued_return  ON Issued_Books(return_date);
