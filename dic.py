
"""NAIJA TRANSLATION - Tkinter GUI"""

import tkinter as tk
from tkinter import ttk, messagebox

# Original Igbo dictionary from the assignment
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

# Translation dictionaries
dictionaries = {
    "Igbo": igbo_dictionary,
    "Yoruba": {},
    "Hausa": {},
    "Efik": {},
    "Nigerian Pidgin": {}
}


def translate():
    language = language_box.get()
    word = word_entry.get().strip().lower()

    if not language:
        messagebox.showwarning(
            "Warning", "Please select a language."
        )
        return

    if not word:
        messagebox.showwarning(
            "Warning", "Please enter a word."
        )
        return

    dictionary = dictionaries[language]

    if word in dictionary:
        result_label.config(
            text=dictionary[word],
            foreground="green"
        )
    elif not dictionary:
        result_label.config(
            text="Translations not yet available.",
            foreground="orange"
        )
    else:
        result_label.config(
            text="Word not found!",
            foreground="red"
        )


def clear():
    word_entry.delete(0, tk.END)
    result_label.config(text="")


# Create main window
root = tk.Tk()
root.title("NAIJA TRANSLATION")
root.geometry("550x430")
root.resizable(False, False)
root.configure(bg="#f4f4f4")

# Main heading
title = tk.Label(
    root,
    text="NAIJA TRANSLATION",
    font=("Arial", 22, "bold"),
    bg="#f4f4f4",
    fg="#173d2a"
)
title.pack(pady=30)

# Language selection
language_label = tk.Label(
    root,
    text="Select Language",
    font=("Arial", 12),
    bg="#f4f4f4"
)
language_label.pack(pady=5)

language_box = ttk.Combobox(
    root,
    values=list(dictionaries.keys()),
    state="readonly",
    width=25,
    font=("Arial", 12)
)
language_box.pack(pady=5)
language_box.set("Igbo")

# Word input
word_label = tk.Label(
    root,
    text="Enter Word",
    font=("Arial", 12),
    bg="#f4f4f4"
)
word_label.pack(pady=(20, 5))

word_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 14),
    justify="center"
)
word_entry.pack(pady=5)

# Translation result
result_heading = tk.Label(
    root,
    text="Translated Word:",
    font=("Arial", 12, "bold"),
    bg="#f4f4f4"
)
result_heading.pack(pady=(20, 5))

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 16, "bold"),
    bg="#f4f4f4"
)
result_label.pack(pady=5)

# Translate button
translate_button = tk.Button(
    root,
    text="TRANSLATE",
    command=translate,
    font=("Arial", 12, "bold"),
    bg="#176b3a",
    fg="white",
    width=18,
    cursor="hand2"
)
translate_button.pack(pady=20)

# Clear button
clear_button = tk.Button(
    root,
    text="CLEAR",
    command=clear,
    font=("Arial", 10),
    width=12
)
clear_button.pack()

# Run application
root.mainloop()
