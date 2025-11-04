# 📚 BookBuddy - Personal Reading Tracker

BookBuddy is a Python-based Command Line Interface (CLI) application designed to help book lovers track their reading habits, manage personal libraries, and reflect on what they've learned from each book.

## ✨ Features

- **📖 Book Management**: Add and organize books with detailed information
- **📊 Progress Tracking**: Monitor reading progress with visual indicators
- **🎯 Multiple Book Types**: Support for regular books, eBooks, and audiobooks
- **📈 Reading Statistics**: View comprehensive reading statistics and completion rates
- **💾 Data Persistence**: Save and load your library using JSON format
- **🔍 Search & Filter**: Find books by status or genre

## 🚀 Getting Started

### Prerequisites

- Python 3.13 or higher
- No additional packages required (uses only standard library)

### Installation

1. Clone or download the project files
2. Navigate to the project directory:
   ```bash
   cd BookBuddy
   ```

### Running the Application

```bash
python main.py
```

## 📁 Project Structure

```
BookBuddy/
├── exceptions/          # Custom exception classes
├── models/             # Core data models (Book, EBook, AudioBook)
├── services/           # Business logic (tracking, progress)
├── storage/            # Data persistence (JSON handling)
├── utils/              # Helpers (decorators, context managers)
├── config/             # Configuration and logging
├── main.py            # CLI interface
└── README.md          # This file
```

## 🎯 Usage

### Main Menu Options

1. **Add New Book** - Register books with title, author, genre, and pages
2. **View All Books** - Browse your entire library with progress status
3. **Log Reading Progress** - Record reading sessions with dates and notes
4. **View Reading Statistics** - See overall progress and completion rates
5. **Save Data** - Manually save your library data
6. **Exit** - Safely exit the application

### Book Types Supported

- **Regular Books**: Traditional physical books
- **EBooks**: Digital books with file size and format information
- **Audiobooks**: Audio versions with duration and narrator details

## 🛠️ Technical Features

- **Object-Oriented Design**: Clean class hierarchy with inheritance
- **Error Handling**: Custom exceptions and validation
- **Data Persistence**: JSON-based storage system
- **Type Hints**: Better code documentation and IDE support
- **Context Managers**: Safe file handling
- **Decorators**: Reusable utility functions

## 🎓 Educational Value

This project demonstrates:

- Python OOP concepts (inheritance, polymorphism)
- CLI application development
- File I/O operations
- Error handling strategies
- Software architecture patterns
- Project organization best practices

## 🔮 Future Enhancements

The ultimate goal is to evolve BookBuddy into a full-featured web application with:

- Web-based interface using Django
- Book recommendations
- Reading challenges
- Community reviews
- Social features
- Mobile app version

## 🤝 Contributing

This is an educational project. Feel free to:

- Suggest improvements
- Report issues
- Fork and modify for your own learning
- Share your enhanced versions


---

**Happy Reading! 📖✨**

*BookBuddy - Tracking your literary journey, one page at a time.*
