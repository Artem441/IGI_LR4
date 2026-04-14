from services import CsvStorage, PickleStorage
from storage import Library

"""
Library Management System

Lab work №4 | Task №1
Title: Library Book Management System with Different Storage Formats

Version: 1.0
Developer: [Belchikov Artem Igorevich]
Date: [11.04.2026]

Description:
This program implements a simple library management system that allows 
adding books, searching by author, sorting by release date, and saving/loading 
data using different storage formats (Pickle and CSV). It demonstrates 
the use of abstract classes, properties, and dependency injection.
"""


def print_menu():
    print("\n--- Меню библиотеки ---")
    print("1. Сохранить данные в Pickle (Двоичный формат)")
    print("2. Сохранить данные в CSV")
    print("3. Загрузить данные из Pickle")
    print("4. Загрузить данные из CSV")
    print("5. Найти книги по автору")
    print("6. Отсортировать каталог по году выпуска")
    print("7. Завершить программу")


def run_task1():
    # Инициализация с хранилищем по умолчанию
    library = Library(CsvStorage())

    while True:
        print_menu()
        choice = input("Выберите пункт меню (1-7): ").strip()

        try:
            if choice == "1":
                library.set_storage(PickleStorage())
                library.save_to_file()
                print("Успешно сохранено!")

            elif choice == "2":
                library.set_storage(CsvStorage())
                library.save_to_file()
                print("Успешно сохранено!")

            elif choice == "3":
                library.set_storage(PickleStorage())
                library.load_from_file()
                print(f"Загружено книг: {len(library.list_of_books)}")

            elif choice == "4":
                library.set_storage(CsvStorage())
                library.load_from_file()
                print(f"Загружено книг: {len(library.list_of_books)}")

            elif choice == "5":
                author = input("Введите фамилию автора для поиска: ")
                results = library.find_by_author(author)
                if results:
                    print(f"\nНайдено книг ({len(results)}):")
                    for b in results:
                        print(f" - {b}")
                else:
                    print("Книги данного автора не найдены.")

            elif choice == "6":
                library.sort_by_date()
                print("\nКаталог отсортирован по дате. Текущий список: ")
                for b in library.list_of_books:
                    print(f" - {b}")

            elif choice == "7":
                print("Завершение работы...")
                break

            else:
                print("Некорректный выбор. Введите число от 1 до 7.")

        except FileNotFoundError as e:
            print(f"\n[Ошибка файла]: {e}")
        except Exception as e:
            print(f"\n[Непредвиденная ошибка]: {e}")


if __name__ == "__main__":
    run_task1()
