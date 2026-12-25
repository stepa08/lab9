text = input()

cleaned = text.lower()  # Приводим к нижнему регистру

for ch in ".,![]()/\\'\"{}|?-_":  # Удаляем ненужные символы
    cleaned = cleaned.replace(ch, " ")

words = cleaned.split()  # Создаем список слов

all_words = set(words)  # Множество всех уникальных слов

# Множество слов, которые встречаются больше одного раза
repeated = {word for word in all_words if words.count(word) > 1}

# Уникальные = все слова минус повторяющиеся
unique_words = all_words - repeated

print(unique_words)