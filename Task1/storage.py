from models import Book
from services import BaseStorage


class Library:
    def __init__(self, storage_type: BaseStorage) -> None:
        """Initialize the Library with a specified storage type."""
        self.set_storage(storage_type)
        self.list_of_books = []
        pass

    def add_book(self, book: Book) -> None:
        """Add a new book to the library's list of books."""
        self.list_of_books.append(book)

    def set_storage(self, storage_type: BaseStorage) -> None:
        """Set the storage type for saving and loading books."""
        self.storage_type = storage_type

    def save_to_file(self):
        """Save all books to a file using the selected storage format."""
        input_str = input("введите имя файла для сохранения книг в него: ")
        input_str = input_str.strip()
        self.storage_type.save(self.list_of_books, input_str)

    def load_from_file(self):
        """Load books from a file using the selected storage format."""
        input_str = input("введите имя файла от куда загрузить кинги: ")
        input_str = input_str.strip()
        self.list_of_books = self.storage_type.load(input_str)

    def find_by_author(self, author_name: str) -> list[Book]:
        """Find and return all books by a specific author."""
        res = []
        for book in self.list_of_books:
            if (
                isinstance(book, Book)
                and book.author.lower() == author_name.strip().lower()
            ):
                res.append(book)
        return res

    def sort_by_date(self) -> None:
        """Sort the list of books by release date in ascending order."""
        self.list_of_books.sort(key=lambda book: book.release_date)
