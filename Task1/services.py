import csv
import pickle
from abc import ABC, abstractmethod
from models import Book


class BaseStorage(ABC):
    @abstractmethod
    def save(self, data, file_name):
        """Save data to a file (abstract method)."""
        pass

    @abstractmethod
    def load(self, file_name) -> list:
        """Load data from a file and return a list of books (abstract method)."""
        pass

class PickleStorage(BaseStorage):
    def save(self, data, file_name):
        """Save books data to a file using Pickle serialization."""
        print(f"Сохранение через Pickle в {file_name}\n")
        with open(file_name, "wb") as f:
            pickle.dump(data, f)

    def load(self, file_name) -> list:
        """Load books from a Pickle file."""
        print(f"Загрузка из Pickle {file_name}\n")
        with open(file_name, "rb") as f:
            return pickle.load(f)

class CsvStorage(BaseStorage):
    def save(self, data: list[Book], file_name: str):
        """Save books data to a CSV file."""
        print(f"Сохранение в Csv{file_name}\n")
        with open(file_name, "w") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "author", "date"])
            writer.writeheader()
            for book in data:
                writer.writerow(book.to_dict())

    def load(self, file_name) -> list:
        """Load books from a CSV file."""
        print(f"Загрузка из Csv{file_name}\n")
        list_of_books = []
        try:
            with open(file_name, "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    list_of_books.append(Book(row["name"], row["author"], row["date"]))
            return list_of_books
        except FileNotFoundError:
            raise FileNotFoundError(f"нету такого файла -> {file_name}")
