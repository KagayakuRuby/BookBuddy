from datetime import datetime


class Book:
    def __init__(self, title, author, genre, pages):
        if not title or not author:
            raise ValueError("Title and author must be provided")

        if pages <= 0:
            raise ValueError("Page count must be positive")

        self.title = title
        self.author = author
        self.genre = genre
        self.pages = pages
        self.read_pages = 0
        self.date_added = datetime.now().strftime("%Y-%m-%d")

    @property
    def progress(self):
        """Calculate reading progress percentage"""
        if self.pages > 0:
            return (self.read_pages / self.pages) * 100
        return 0

    @property
    def status(self):
        """Book status"""
        if self.read_pages == 0:
            return "Not Started"
        elif self.read_pages >= self.pages:
            return "Completed"
        else:
            return "In Progress"

    def add_reading_session(self, pages_read):
        """Add reading session"""
        if pages_read <= 0:
            raise ValueError("Pages read must be positive")

        self.read_pages += pages_read
        if self.read_pages > self.pages:
            self.read_pages = self.pages

    def to_dict(self):
        """Convert book to dictionary"""
        return {
            'title': self.title,
            'author': self.author,
            'genre': self.genre,
            'pages': self.pages,
            'read_pages': self.read_pages,
            'date_added': self.date_added,
            'type': 'book'
        }

    @classmethod
    def from_dict(cls, data):
        """Create book from dictionary"""
        book = cls(data['title'], data['author'], data['genre'], data['pages'])
        book.read_pages = data.get('read_pages', 0)
        book.date_added = data.get('date_added', book.date_added)
        return book

    def __str__(self):
        return f"{self.title} by {self.author} - {self.pages} pages ({self.status})"