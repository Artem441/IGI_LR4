from file_manager import FileManager
import re

class TextProcessor:

    @staticmethod
    def count_sentences(text: str) -> int:
        """Подсчитывает и возвращает количество предложений в тексте."""
        text = text.strip()
        list_of_sentences = re.split(r"[!?.]+\s+", text)
        res = len(list_of_sentences)
        FileManager.save_info(f"количество предложений в тексте -> {res}\n")
        return res

    @staticmethod
    def count_all_kind_of_sentences(text: str) -> dict:
        """Подсчитывает и возвращает количество повествовательных, побудительных и вопросительных предложений."""
        list_of_sentences = re.findall(r"[!?.]+\s+", text)
        narrative_sentences_count = 0
        motive_sentences_count = 0
        question_sentences_count = 0
        for s in list_of_sentences:
            if "." in s:
                narrative_sentences_count += 1
            elif "!" in s:
                motive_sentences_count += 1
            elif "?" in s:
                question_sentences_count += 1
        res = {
            "narrative": narrative_sentences_count,
            "motive": motive_sentences_count,
            "question": question_sentences_count,
        }
        FileManager.save_info(
            f"повествовательных предложений -> {res['narrative']}\n"
            f"побудительных предложений -> {res['motive']}\n"
            f"вопросительных предложений -> {res['question']}\n"
        )
        return res

    @staticmethod
    def count_average_sentence_len(text: str) -> float:
        """Вычисляет и возвращает среднюю длину предложения в символах."""
        sent_count = TextProcessor.count_sentences(text)
        text__word_symbls = re.findall(r"[A-Za-z0-9]", text)
        res = float(len(text__word_symbls)) / float(sent_count)
        FileManager.save_info(f"средняя длина придложений в символах -> {res}\n")
        return res

    @staticmethod
    def count_avarage_word_len(text: str) -> float:
        """Вычисляет и возвращает среднюю длину слова в тексте."""
        text = text.strip()
        new_text = re.sub(r"[!?.]+", "", text)
        list_of_words = re.split(r"\s+", new_text)
        count = 0
        for word in list_of_words:
            count += len(word)
        res = float(count) / float(len(list_of_words))
        FileManager.save_info(f"средняя длина слова в тексте -> {res}\n")
        return res

    @staticmethod
    def get_num_of_emojis(text: str) -> int:
        """Находит все смайлики в тексте и возвращает их количество."""
        list_of_emoji = re.findall(r"[;:]+-*(?:\(+|\)+|\[+|\]+)", text)
        res = len(list_of_emoji)
        smiles = ""
        for smile in list_of_emoji:
            smiles += smile + " | "
        FileManager.save_info(
            f"количство смайликов в тексте в тексте -> {res}\n" + smiles + "\n"
        )
        return res