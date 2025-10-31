class ReadingTracker:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        return True

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        raise ValueError(f"Book '{title}' not found")

    def log_reading(self, title, date, pages_read, notes=""):
        book = self.find_book(title)

        if pages_read <= 0:
            raise ValueError("Pages read must be positive")

        # Create reading log
        book.add_reading_session(pages_read)
        return True

    def get_books_by_status(self, status):
        return [book for book in self.books if book.status == status]

    def get_books_by_genre(self, genre):
        return [book for book in self.books if book.genre.lower() == genre.lower()]