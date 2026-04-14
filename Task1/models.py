from datetime import date


class Book:
    def __init__(self, name: str, author: str, release_date: str | date) -> None:
        """Initialize a Book object with name, author and release date."""
        self.name = name
        self.author = author
        self.release_date = release_date

    def __repr__(self) -> str:
        """Return string representation of the Book object."""
        return f"name : {self.name} | author : {self.author} | release Date : {self.release_date}\n"

    @property
    def release_date(self) -> date:
        """Get the release date of the book."""
        return self._release_date

    @release_date.setter
    def release_date(self, value):
        """Set and validate the release date of the book."""
        if isinstance(value, str):
            try:
                value = date.fromisoformat(value)
            except ValueError:
                raise ValueError(
                    "Дата должна быть в формате YYYY-MM-DD (например: 2025-04-11)"
                ) from None
        if not isinstance(value, date):
            raise TypeError(
                "release_date должен быть объектом date или строкой в формате YYYY-MM-DD"
            )
        if date.today() < value:
            raise ValueError("книга не может выйты позже текущей даты") from None
        self._release_date = value

    @property
    def name(self) -> str:
        """Get the name of the book."""
        return self._name

    @name.setter
    def name(self, value):
        """Set and validate the book name."""
        if not value or not isinstance(value, str):
            raise ValueError("Имя книги должно быть непустой строкой")
        self._name = value.strip()

    @property
    def author(self) -> str:
        """Get the author of the book."""
        return self._author

    @author.setter
    def author(self, value):
        """Set and validate the book author."""
        if not value or not isinstance(value, str):
            raise ValueError("Автор должен быть строкой")
        self._author = value.strip()

    def to_dict(self) -> dict:
        """Convert the Book object to a dictionary for serialization."""
        return {"name": self.name, "author": self.author, "date": self.release_date}
