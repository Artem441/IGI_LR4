import zipfile

class FileManager:
    input_file_name = "input.txt"
    output_file_name = "output.txt"
    zip_file_name = "output_task2.zip"

    @staticmethod
    def load_text(file_name: str) -> str:
        """Читает и возвращает содержимое текстового файла по указанному пути."""
        with open(file_name) as f:
            return f.read()

    @staticmethod
    def save_info(information: str) -> None:
        """Дописывает переданную строку в выходной файл, определённый статической переменной класса."""
        with open(FileManager.output_file_name, mode="a") as f:
            f.write(information)

    @staticmethod
    def clear_file(file_name: str) -> None:
        """Очищает содержимое файла по указанному пути."""
        file = open(file_name, "w")
        file.close()

    @staticmethod
    def archive_file(zip_name: str, file_name: str) -> None:
        """Создаёт zip-архив и помещает в него указанный файл."""
        with zipfile.ZipFile(zip_name, "w") as zf:
            zf.write(file_name)

    @staticmethod
    def get_zip_info(archive_path: str, filename: str) -> None:
        """Выводит основную информацию о файле внутри zip-архива."""
        with zipfile.ZipFile(archive_path, "r") as zf:
            info = zf.getinfo(filename)
            print(f"Файл:        {info.filename}")
            print(f"Оригинал:    {info.file_size} байт")
            print(f"Сжатый:      {info.compress_size} байт")
            print(
                f"Сжатие:      {(1 - info.compress_size / info.file_size) * 100:.1f}%"
            )
            print(f"Дата:        {info.date_time}")
            print(f"CRC:         {info.CRC}")