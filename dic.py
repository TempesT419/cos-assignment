"""Translate a set of 20 English words into Igbo."""

# English words are the keys; Igbo translations are the values.
igbo_dictionary = {
    "hello": "ndewo",
    "water": "mmiri",
    "food": "nri",
    "house": "ụlọ",
    "book": "akwụkwọ",
    "school": "ụlọ akwụkwọ",
    "sun": "anyanwụ",
    "moon": "ọnwa",
    "tree": "osisi",
    "child": "nwa",
    "mother": "nne",
    "father": "nna",
    "friend": "enyi",
    "love": "ịhụnanya",
    "thank you": "daalụ",
    "good morning": "ụtụtụ ọma",
    "come": "bịa",
    "go": "gaa",
    "we": "anyị",
    "life": "ndụ",
}


def main():
    language = input("Choose a language to translate into (Igbo): ").strip().lower()

    if language not in {"igbo", "ibo"}:
        print("Invalid language choice. Please run the program again and enter Igbo.")
        return

    print("\nEnglish → Igbo")
    for english_word, igbo_word in igbo_dictionary.items():
        print(f"{english_word}: {igbo_word}")


if __name__ == "__main__":
    main()

