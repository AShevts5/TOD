import csv
import re
import string
from pathlib import Path

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

DATA_PATH = Path("punk_rock_lyrics_data.csv")
OUT_PATH = Path("result.txt")


def load_lyrics(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def clean_text(text: str) -> str:
    """ html, пунктуация, лишние символы """
    text = text.lower()
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = text.replace("'", "")
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"[^a-zA-Zа-яА-ЯёЁ\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def tokenize_text(text: str) -> list[str]:
    """ токенизация """
    return word_tokenize(text)


def remove_stopwords(tokens: list[str], stop_words: set[str]) -> list[str]:
    """ Удаление стоп-слов """
    return [token for token in tokens if token not in stop_words and len(token) > 1]


def stem_tokens(tokens: list[str], stemmer: PorterStemmer) -> list[str]:
    """ Стемминг: слова приводятся к основе """
    return [stemmer.stem(token) for token in tokens]


def preprocess_lyrics(text: str, stop_words: set[str], stemmer: PorterStemmer) -> dict:
    cleaned = clean_text(text)
    tokens = tokenize_text(cleaned)
    tokens_wo_stop = remove_stopwords(tokens, stop_words)
    stemmed = stem_tokens(tokens_wo_stop, stemmer)
    return {
        "cleaned": cleaned,
        "tokens": tokens,
        "tokens_wo_stop": tokens_wo_stop,
        "stemmed": stemmed,
    }


def main() -> None:
    rows = load_lyrics(DATA_PATH)
    sample = rows[:50]

    english_stops = set(stopwords.words("english"))
    german_stops = set(stopwords.words("german"))
    stop_words = english_stops | german_stops
    stemmer = PorterStemmer()

    processed_corpus = []

    with OUT_PATH.open("w", encoding="utf-8") as out:
        print(f"Загружено треков: {len(rows)}", file=out)
        print("Столбцы:", list(rows[0].keys()), file=out)

        for i, row in enumerate(sample, start=1):
            lyrics = row["Lyrics"]
            result = preprocess_lyrics(lyrics, stop_words, stemmer)
            processed_corpus.append(result["stemmed"])

            print("\nРезультат обработки:", file=out)
            print(f"{i}. {row['Group Name']} - {row['Song Name']}", file=out)
            print("ИСХОДНЫЙ ТЕКСТ:", lyrics[:180], "...", file=out)
            print("ПОСЛЕ ОЧИСТКИ:", result["cleaned"][:180], "...", file=out)
            print("ТОКЕНЫ:", result["tokens"][:20], file=out)
            print("БЕЗ СТОП-СЛОВ:", result["tokens_wo_stop"][:20], file=out)
            print("ПОСЛЕ СТЕММИНГА:", result["stemmed"][:20], file=out)

        all_tokens = [token for song_tokens in processed_corpus for token in song_tokens]
        unique_tokens = sorted(set(all_tokens))

        print("\n" + "_" * 70, file=out)
        print("Всего токенов после обработки:", len(all_tokens), file=out)
        print("Уникальных токенов:", len(unique_tokens), file=out)
        print("Первые 30 уникальных токенов:", unique_tokens[:30], file=out)

    print(f"Результат записан в файлик {OUT_PATH.resolve()}")


if __name__ == "__main__":
    main()