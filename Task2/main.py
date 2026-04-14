from file_manager import FileManager
from text_processor import TextProcessor
from personal_tasks import UniqueTextProcessor
import os


"""
Text Processing System
Lab work №4 | Task №2
Title: Text Analysis and Processing System with File Archiving
Version: 1.0
Developer: [Belchikov Artem Igorevich]
Date: [12.04.2026]
Description:
This program implements a text analysis system that performs various 
operations on text data: counting sentences and their types, calculating 
average word and sentence lengths, finding duplicates, searching for emails, 
detecting emoticons, and modifying text using regular expressions. 
Results are saved to a file and archived using ZIP format. 
It demonstrates the use of static methods, regular expressions, 
and file management with archiving.
"""


def task2():
    FileManager.clear_file(FileManager.output_file_name)
    while True:
        try:
            num = input(
                 "----------------------------------Menu----------------------------------\n"
                "введите 0 - чтобы выбрать файл и получить по нему детальную информацию\n"
                "введите 1 - чтобы выбрать и проанализировать заготовленный файл\n"
                "введите 2 - чтобы закончить\n"
            )
            num = int(num)
            match num:
                case 0:
                    file_name = input(
                        "введите имя файла, который нужно проанализировать\n"
                    )
                    FileManager.input_file_name = file_name.strip()
                    if not (os.path.exists(file_name)):
                        raise ValueError("нет такого файла")
                    process_file(FileManager.input_file_name)
                    # тут вызов всех функций аналиха и в них все сохраняеться в определенном файле
                case 1:
                    FileManager.input_file_name = FileManager.input_file_name
                    process_file(FileManager.input_file_name)
                case 2:
                    print("Программа завершена!")
                    break
                case _:
                    print("некоррентный ввод")
        except Exception:
            print("Возникла ошибка в ходе выполнения программы возвращаемся в меню\n")


def process_file(file_name: str) -> None:
    text = FileManager.load_text(file_name)
    TextProcessor.count_sentences(text)
    TextProcessor.count_all_kind_of_sentences(text)
    TextProcessor.count_average_sentence_len(text)
    TextProcessor.count_avarage_word_len(text)
    TextProcessor.get_num_of_emojis(text)
    # личное задание
    UniqueTextProcessor.get_dict_of_users_and_emails(text)
    UniqueTextProcessor.count_number_of_words_and_display_odd(text)
    UniqueTextProcessor.find_shortest_word_starts_with_i(text)
    UniqueTextProcessor.find_duplicates(text)
    UniqueTextProcessor.modify_text(text)
    print(
        f"Анализ файла {FileManager.input_file_name} был произведён успешно результаты размещены в {FileManager.output_file_name}"
    )
    print(FileManager.load_text(FileManager.output_file_name))
    # упаковывание реузльтатов в zip-архив и получение информации о нём
    print("упаковывание реузльтатов в zip-архив и получение информации о нём\n")
    FileManager.archive_file(FileManager.zip_file_name, FileManager.output_file_name)
    FileManager.get_zip_info(FileManager.zip_file_name, FileManager.output_file_name)


if __name__ == "__main__":
    task2()
