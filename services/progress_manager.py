class ProgressManager:
    def __init__(self, reading_tracker):
        self.tracker = reading_tracker

    def get_overall_progress(self):
        if not self.tracker.books:
            return {
                'total_books': 0,
                'completed': 0,
                'in_progress': 0,
                'not_started': 0,
                'total_pages': 0,
                'pages_read': 0,
                'completion_rate': 0
            }

        total_books = len(self.tracker.books)
        completed = len([b for b in self.tracker.books if b.status == "Completed"])
        in_progress = len([b for b in self.tracker.books if b.status == "In Progress"])
        not_started = len([b for b in self.tracker.books if b.status == "Not Started"])

        total_pages = sum(b.pages for b in self.tracker.books)
        pages_read = sum(b.read_pages for b in self.tracker.books)

        completion_rate = (completed / total_books * 100) if total_books > 0 else 0

        return {
            'total_books': total_books,
            'completed': completed,
            'in_progress': in_progress,
            'not_started': not_started,
            'total_pages': total_pages,
            'pages_read': pages_read,
            'completion_rate': completion_rate
        }