from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
import os

app = Flask(__name__)
CORS(app)

# Get MongoDB connection details from environment variables
MONGODB_USER = os.getenv('MONGODB_USER')
MONGODB_PASS = os.getenv('MONGODB_PASS')
MONGODB_DATABASE = os.getenv('MONGODB_DATABASE')
MONGODB_HOST = os.getenv('MONGODB_HOST', 'mongodb-service')
MONGODB_PORT = os.getenv('MONGODB_PORT', '27017')

# Construct MongoDB connection string
mongodb_uri = f"mongodb://{MONGODB_USER}:{MONGODB_PASS}@{MONGODB_HOST}:{MONGODB_PORT}/{MONGODB_DATABASE}?authSource=admin"

# Connect to MongoDB with retry logic
import time
max_retries = 5
retry_delay = 5

client = None
db = None
books_collection = None

for attempt in range(max_retries):
    try:
        client = MongoClient(mongodb_uri, serverSelectionTimeoutMS=5000)
        # Test connection
        client.admin.command('ping')
        db = client[MONGODB_DATABASE]
        books_collection = db['books']
        print(f"✅ Connected to MongoDB at {MONGODB_HOST}:{MONGODB_PORT}")
        break
    except Exception as e:
        print(f"⚠️  MongoDB connection attempt {attempt + 1}/{max_retries} failed: {e}")
        if attempt < max_retries - 1:
            print(f"   Retrying in {retry_delay} seconds...")
            time.sleep(retry_delay)
        else:
            print(f"❌ Failed to connect to MongoDB after {max_retries} attempts")
            client = None

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/api/books', methods=['GET'])
def get_books():
    if books_collection is None:
        return jsonify({"error": "Database not connected"}), 503
    try:
        books = list(books_collection.find({}, {'_id': 0, 'id': 1, 'title': 1, 'author': 1}))
        return jsonify(books), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/books', methods=['POST'])
def add_book():
    if books_collection is None:
        return jsonify({"error": "Database not connected"}), 503
    try:
        data = request.json
        if not data or not data.get('title') or not data.get('author'):
            return jsonify({"error": "Title and author are required"}), 400
        book_count = books_collection.count_documents({})
        book = {
            'id': str(book_count + 1),
            'title': data.get('title'),
            'author': data.get('author')
        }
        books_collection.insert_one(book)
        # Remove _id from response
        book.pop('_id', None)
        return jsonify(book), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

