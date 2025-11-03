import React, { useState, useEffect } from 'react';
import './App.css';

// Use environment variable or default to relative path for Ingress routing
// For local dev: use full URL, for K8s: use relative path that goes through Ingress
const API_URL = process.env.REACT_APP_API_URL || '';

function App() {
  const [books, setBooks] = useState([]);
  const [title, setTitle] = useState('');
  const [author, setAuthor] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchBooks();
  }, []);

  const fetchBooks = async () => {
    try {
      const url = API_URL ? `${API_URL}/api/books` : '/api/books';
      const response = await fetch(url);
      const data = await response.json();
      setBooks(data);
    } catch (error) {
      console.error('Error fetching books:', error);
    }
  };

  const addBook = async (e) => {
    e.preventDefault();
    if (!title || !author) return;

    setLoading(true);
    try {
      const url = API_URL ? `${API_URL}/api/books` : '/api/books';
      const response = await fetch(url, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ title, author }),
      });
      const newBook = await response.json();
      setBooks([...books, newBook]);
      setTitle('');
      setAuthor('');
    } catch (error) {
      console.error('Error adding book:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>BookHub</h1>
        <p>Manage your book collection</p>
      </header>
      <main>
        <div className="book-form">
          <h2>Add New Book</h2>
          <form onSubmit={addBook}>
            <input
              type="text"
              placeholder="Book Title"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              required
            />
            <input
              type="text"
              placeholder="Author"
              value={author}
              onChange={(e) => setAuthor(e.target.value)}
              required
            />
            <button type="submit" disabled={loading}>
              {loading ? 'Adding...' : 'Add Book'}
            </button>
          </form>
        </div>
        <div className="books-list">
          <h2>Books ({books.length})</h2>
          {books.length === 0 ? (
            <p>No books yet. Add your first book!</p>
          ) : (
            <ul>
              {books.map((book) => (
                <li key={book.id}>
                  <strong>{book.title}</strong> by {book.author}
                </li>
              ))}
            </ul>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;

