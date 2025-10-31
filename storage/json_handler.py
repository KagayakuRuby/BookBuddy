import json
import os


class JSONHandler:
    def __init__(self, file_path="library.json"):
        self.file_path = file_path

    def save_books(self, books):
        try:
            books_data = [book.to_dict() for book in books]

            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(books_data, file, indent=2, ensure_ascii=False)

            return True
        except Exception as e:
            raise Exception(f"Error saving data: {str(e)}")

    def load_books(self):
        try:
            if not os.path.exists(self.file_path):
                return []

            with open(self.file_path, 'r', encoding='utf-8') as file:
                books_data = json.load(file)

            books = []
            for data in books_data:
                book_type = data.get('type', 'book')

                if book_type == 'ebook':
                    from ..models.ebook import EBook
                    book = EBook.from_dict(data)
                elif book_type == 'audiobook':
                    from ..models.audiobook import AudioBook
                    book = AudioBook.from_dict(data)
                else:
                    from ..models.book import Book
                    book = Book.from_dict(data)

                books.append(book)

            return books
        except Exception as e:
            raise Exception(f"Error loading data: {str(e)}")