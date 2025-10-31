from .book import Book


class AudioBook(Book):
    def __init__(self, title, author, genre, pages, duration, narrator):
        super().__init__(title, author, genre, pages)

        if duration <= 0:
            raise ValueError("Duration must be positive")
        if not narrator:
            raise ValueError("Narrator must be specified")

        self.duration = duration
        self.narrator = narrator

    def to_dict(self):
        data = super().to_dict()
        data.update({
            'duration': self.duration,
            'narrator': self.narrator,
            'type': 'audiobook'
        })
        return data

    @classmethod
    def from_dict(cls, data):
        audiobook = cls(
            data['title'], data['author'], data['genre'], data['pages'],
            data['duration'], data['narrator']
        )
        audiobook.read_pages = data.get('read_pages', 0)
        audiobook.date_added = data.get('date_added', audiobook.date_added)
        return audiobook

    def __str__(self):
        return f"{super().__str__()} [AudioBook - {self.duration}hrs, narrated by {self.narrator}]"