from .book import Book


class EBook(Book):
    def __init__(self, title, author, genre, pages, file_size, format_type):
        super().__init__(title, author, genre, pages)

        if file_size <= 0:
            raise ValueError("File size must be positive")
        if not format_type:
            raise ValueError("Format type must be specified")

        self.file_size = file_size
        self.format_type = format_type

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'file_size': self.file_size,
            'format_type': self.format_type,
            'type': 'ebook'
        })
        return data

    @classmethod
    def from_dict(cls, data):
        ebook = cls(
            data['title'], data['author'], data['genre'], data['pages'],
            data['file_size'], data['format_type']
        )
        ebook.read_pages = data.get('read_pages', 0)
        ebook.date_added = data.get('date_added', ebook.date_added)
        return ebook

    def __str__(self):
        return f"{super().__str__()} [EBook - {self.format_type}, {self.file_size}MB]"