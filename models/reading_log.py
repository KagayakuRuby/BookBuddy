from datetime import datetime


class ReadingLog:
    def __init__(self, date, pages_read, notes=""):
        # Validate date
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date format must be YYYY-MM-DD")

        if pages_read <= 0:
            raise ValueError("Pages read must be positive")

        self.date = date
        self.pages_read = pages_read
        self.notes = notes

    def to_dict(self):
        return {
            'date': self.date,
            'pages_read': self.pages_read,
            'notes': self.notes
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data['date'], data['pages_read'], data.get('notes', ''))

    def __str__(self):
        return f"Read {self.pages_read} pages on {self.date}"