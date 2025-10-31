import sys
import os

# Add project folders to path
sys.path.append(os.path.dirname(__file__))

from models.book import Book
from models.ebook import EBook
from models.audiobook import AudioBook
from services.reading_tracker import ReadingTracker
from services.progress_manager import ProgressManager
from storage.json_handler import JSONHandler


def main():
    tracker = ReadingTracker()
    progress_manager = ProgressManager(tracker)
    storage = JSONHandler()

    # Load saved data
    try:
        saved_books = storage.load_books()
        for book in saved_books:
            tracker.add_book(book)
        print("✅ Data loaded successfully")
    except Exception as e:
        print(f"⚠️  Error loading data: {e}")

    while True:
        print("\n" + "=" * 50)
        print("📚 BOOKBUDDY - Reading Management System")
        print("=" * 50)
        print("1. Add New Book")
        print("2. View All Books")
        print("3. Log Reading Progress")
        print("4. View Reading Statistics")
        print("5. Save Data")
        print("6. Exit")
        print("=" * 50)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_book_menu(tracker, storage)
        elif choice == "2":
            view_books_menu(tracker)
        elif choice == "3":
            log_reading_menu(tracker, storage)
        elif choice == "4":
            show_progress_menu(progress_manager)
        elif choice == "5":
            save_data_menu(tracker, storage)
        elif choice == "6":
            print("👋 Thank you for using BookBuddy! Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please enter a number between 1-6.")


def add_book_menu(tracker, storage):
    print("\n📘 Add New Book")
    print("1. Regular Book")
    print("2. EBook")
    print("3. AudioBook")

    try:
        choice = input("Choose book type (1-3): ").strip()

        title = input("Book title: ").strip()
        author = input("Author: ").strip()
        genre = input("Genre: ").strip()
        pages = int(input("Total pages: ").strip())

        if choice == "1":
            book = Book(title, author, genre, pages)
        elif choice == "2":
            file_size = float(input("File size (MB): ").strip())
            format_type = input("Format (EPUB/PDF): ").strip()
            book = EBook(title, author, genre, pages, file_size, format_type)
        elif choice == "3":
            duration = float(input("Duration (hours): ").strip())
            narrator = input("Narrator: ").strip()
            book = AudioBook(title, author, genre, pages, duration, narrator)
        else:
            print("❌ Invalid choice!")
            return

        tracker.add_book(book)
        storage.save_books(tracker.books)
        print(f"✅ Book '{title}' added successfully!")

    except (ValueError, Exception) as e:
        print(f"❌ Error: {e}")


def view_books_menu(tracker):
    if not tracker.books:
        print("\n📚 Your library is empty!")
        return

    print(f"\n📚 Your Library ({len(tracker.books)} books):")
    for i, book in enumerate(tracker.books, 1):
        status_icon = "✅" if book.status == "Completed" else "📖" if book.status == "In Progress" else "📕"
        print(f"{i}. {status_icon} {book}")


def log_reading_menu(tracker, storage):
    try:
        title = input("Book title: ").strip()
        date = input("Date (YYYY-MM-DD): ").strip()
        pages_read = int(input("Pages read: ").strip())
        notes = input("Notes (optional): ").strip()

        tracker.log_reading(title, date, pages_read, notes)
        storage.save_books(tracker.books)
        print("✅ Reading progress logged successfully!")

    except ValueError as e:
        print(f"❌ {e}")
    except Exception as e:
        print(f"❌ Error: {e}")


def show_progress_menu(progress_manager):
    progress = progress_manager.get_overall_progress()

    print("\n📊 Reading Statistics:")
    print(f"📚 Total books: {progress['total_books']}")
    print(f"✅ Completed books: {progress['completed']}")
    print(f"📖 Books in progress: {progress['in_progress']}")
    print(f"📕 Books not started: {progress['not_started']}")
    print(f"📄 Pages read: {progress['pages_read']} of {progress['total_pages']}")
    print(f"📈 Completion rate: {progress['completion_rate']:.1f}%")


def save_data_menu(tracker, storage):
    try:
        storage.save_books(tracker.books)
        print("✅ Data saved successfully!")
    except Exception as e:
        print(f"❌ Error saving data: {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Program stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)