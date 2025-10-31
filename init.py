"""
BookBuddy - سیستم مدیریت مطالعه و کتابخانه شخصی
"""

__version__ = '1.0.0'
__author__ = 'BookBuddy Team'

from .models import Book, EBook, AudioBook, ReadingLog
from .services import ReadingTracker, ProgressManager
from .storage import JSONHandler
from .exceptions import (
    BookBuddyError, 
    BookNotFoundError, 
    InvalidBookError, 
    InvalidPageError, 
    StorageError
)

__all__ = [
    'Book', 'EBook', 'AudioBook', 'ReadingLog',
    'ReadingTracker', 'ProgressManager', 
    'JSONHandler',
    'BookBuddyError', 'BookNotFoundError', 'InvalidBookError', 
    'InvalidPageError', 'StorageError'
]