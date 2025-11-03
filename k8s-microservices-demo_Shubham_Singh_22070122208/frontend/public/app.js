// API Base URL
const API_BASE = '/api';

// Check service health
async function checkHealth() {
    // Check frontend
    try {
        const response = await fetch('/health');
        const data = await response.json();
        updateStatus('frontend-status', data.status === 'healthy');
    } catch (error) {
        updateStatus('frontend-status', false);
    }

    // Check backend and database
    try {
        const response = await fetch(`${API_BASE}/health`);
        const data = await response.json();
        updateStatus('backend-status', data.status === 'healthy');
        updateStatus('db-status', data.database === 'connected');
    } catch (error) {
        updateStatus('backend-status', false);
        updateStatus('db-status', false);
    }
}

function updateStatus(elementId, isHealthy) {
    const element = document.getElementById(elementId);
    element.textContent = isHealthy ? 'Healthy' : 'Unhealthy';
    element.className = `status-badge ${isHealthy ? 'healthy' : 'unhealthy'}`;
}

// Load books from API
async function loadBooks() {
    const booksList = document.getElementById('books-list');
    booksList.innerHTML = '<p class="loading">Loading books...</p>';

    try {
        const response = await fetch(`${API_BASE}/books`);
        const data = await response.json();

        if (data.success && data.data.length > 0) {
            booksList.innerHTML = '';
            data.data.forEach(book => {
                const bookCard = createBookCard(book);
                booksList.appendChild(bookCard);
            });
        } else {
            booksList.innerHTML = '<p class="loading">No books found. Add your first book!</p>';
        }
    } catch (error) {
        console.error('Error loading books:', error);
        booksList.innerHTML = '<div class="error-message">Failed to load books. Please check if backend service is running.</div>';
    }
}

// Create book card element
function createBookCard(book) {
    const card = document.createElement('div');
    card.className = 'book-card';
    card.innerHTML = `
        <h3>${escapeHtml(book.title)}</h3>
        <p><strong>Author:</strong> ${escapeHtml(book.author)}</p>
        ${book.isbn ? `<p><strong>ISBN:</strong> ${escapeHtml(book.isbn)}</p>` : ''}
        ${book.published_year ? `<p><strong>Year:</strong> ${book.published_year}</p>` : ''}
        <div class="book-meta">ID: ${book.id}</div>
        <button class="delete-btn" onclick="deleteBook(${book.id})">Delete</button>
    `;
    return card;
}

// Escape HTML to prevent XSS
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Add new book
async function addBook(event) {
    event.preventDefault();

    const title = document.getElementById('title').value;
    const author = document.getElementById('author').value;
    const isbn = document.getElementById('isbn').value;
    const published_year = document.getElementById('published_year').value;

    const bookData = {
        title,
        author,
        isbn: isbn || null,
        published_year: published_year ? parseInt(published_year) : null
    };

    try {
        const response = await fetch(`${API_BASE}/books`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(bookData)
        });

        const data = await response.json();

        if (data.success) {
            // Reset form
            document.getElementById('bookForm').reset();
            // Reload books
            loadBooks();
            alert('Book added successfully!');
        } else {
            alert('Failed to add book: ' + (data.error || 'Unknown error'));
        }
    } catch (error) {
        console.error('Error adding book:', error);
        alert('Failed to add book. Please check if backend service is running.');
    }
}

// Delete book
async function deleteBook(id) {
    if (!confirm('Are you sure you want to delete this book?')) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/books/${id}`, {
            method: 'DELETE'
        });

        const data = await response.json();

        if (data.success) {
            loadBooks();
            alert('Book deleted successfully!');
        } else {
            alert('Failed to delete book: ' + (data.error || 'Unknown error'));
        }
    } catch (error) {
        console.error('Error deleting book:', error);
        alert('Failed to delete book. Please check if backend service is running.');
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    // Check health every 10 seconds
    checkHealth();
    setInterval(checkHealth, 10000);

    // Load books
    loadBooks();

    // Setup form handler
    document.getElementById('bookForm').addEventListener('submit', addBook);

    // Setup refresh button
    document.getElementById('refreshBtn').addEventListener('click', loadBooks);
});

