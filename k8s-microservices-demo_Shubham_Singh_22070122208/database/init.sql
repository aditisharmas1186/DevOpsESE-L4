-- BookHub Database Initialization
CREATE DATABASE IF NOT EXISTS bookhub;

\c bookhub;

-- Create books table
CREATE TABLE IF NOT EXISTS books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    isbn VARCHAR(50),
    published_year INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample data
INSERT INTO books (title, author, isbn, published_year) VALUES
    ('The Great Gatsby', 'F. Scott Fitzgerald', '978-0-7432-7356-5', 1925),
    ('To Kill a Mockingbird', 'Harper Lee', '978-0-06-112008-4', 1960),
    ('1984', 'George Orwell', '978-0-452-28423-4', 1949)
ON CONFLICT DO NOTHING;

