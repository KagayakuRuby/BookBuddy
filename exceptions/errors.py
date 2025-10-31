class BookBuddyError(Exception):
    """Base exception for BookBuddy application"""
    pass

class BookNotFoundError(BookBuddyError):
    """Raised when a book is not found"""
    def __init__(self, book_title):
        super().__init__(f"Book '{book_title}' not found")
        self.book_title = book_title

class InvalidBookError(BookBuddyError):
    """Raised when invalid book data is provided"""
    def __init__(self, message="Invalid book data"):
        super().__init__(message)

class InvalidPageError(BookBuddyError):
    """Raised when page count is invalid"""
    def __init__(self, pages):
        super().__init__(f"Page count must be positive: {pages}")

class StorageError(BookBuddyError):
    """Raised when there's a problem with data storage"""
    def __init__(self, message="Error in data storage"):
        super().__init__(message)