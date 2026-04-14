from file_manager import FileManager
import re

class UniqueTextProcessor:

    @staticmethod
    def get_dict_of_users_and_emails(text: str) -> list:
        """Находит и возвращает список пар (имя, email) из текста."""
        res = re.findall(
            r"(?P<name>[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)[\s\(\<]+(?P<email>[\w\.-]+@[\w\.-]+)",
            text,
        )
        FileManager.save_info(
            f"в файле найдено всего {len(res)} почт(ы) связанн(ых)ые с людьми\n"
            + str(res) + "\n"
        )
        return res

    @staticmethod
    def modify_text(text: str) -> str:
        """Заменяет все фрагменты вида $v_(i)$ на v[i] в тексте."""
        new_text = re.sub(r'\$v_\((\w)\)\$', r'v[\1]', text)
        FileManager.save_info("всех фрагментов вида $v_(i)$ на v[i]\n" + new_text + '\n')
        return new_text

    @staticmethod
    def count_number_of_words_and_display_odd(text: str) -> list:
        """Подсчитывает количество слов в тексте и возвращает список слов нечётной длины."""
        text = text.strip()
        new_text = re.sub(r"[!?\.,\(\)<>\[\]]+", "", text)
        list_of_words = re.split(r"\s+", new_text)
        number_of_words = len(list_of_words)
        odd_words = [word for word in list_of_words if len(word) % 2 == 1]
        FileManager.save_info(
            f"в тексте всего столько слов -> {number_of_words}\nвсе нечетные слова:"
            + str(odd_words) + "\n"
        )
        return odd_words

    @staticmethod
    def find_shortest_word_starts_with_i(text: str) -> str:
        """Находит и возвращает кратчайшее слово, начинающееся на букву 'i'."""
        text = text.strip()
        new_text = re.sub(r"[!?\.,\(\)<>\[\]]+", "", text)
        list_of_words = re.split(r"\s+", new_text)
        res = "empty"
        for word in list_of_words:
            if word[0].lower() == 'i':
                if res == "empty":
                    res = word
                elif len(res) > len(word):
                    res = word
        FileManager.save_info(
            f"самое короткое или 1 из самых коротких слов в тексте начинающихся на 'i' -> {res}\n"
        )
        return res

    @staticmethod
    def find_duplicates(text: str) -> set[str]:
        """Находит и возвращает множество слов, встречающихся в тексте более одного раза."""
        text = text.strip()
        new_text = re.sub(r"[!?\.,\(\)<>\[\]]+", "", text)
        new_text = new_text.lower()
        list_of_words = re.split(r"\s+", new_text)
        duplicates = set()
        for word in list_of_words:
            counter = 0
            for word2 in list_of_words:
                if word == word2:
                    counter += 1
            if counter > 1:
                duplicates.add(word)
        FileManager.save_info(
            f"в тексте количество дупликатов -> {len(duplicates)}: {str(duplicates)}\n"
        )
        return duplicates