text = input()

cleaned = text.lower()  # Приводим к нижнему регистру

for ch in ".,![]()/\\'\"{}|?-_":  # Удаляем ненужные символы
    cleaned = cleaned.replace(ch, " ")

words = cleaned.split()  # Создаем список слов

all_words = set(words)  # Множество всех уникальных слов

# Множество слов, которые встречаются больше одного раза
repeated = {word for word in all_words if words.count(word) > 1}

# находим разность множеств
unique_words = all_words - repeated

print(f"{unique_words} - слова которые встречаются один раз, повторяющихся слов нет")
print(f"{all_words} - убрали все дубликаты")
print(f"{repeated} - слова, встречающиеся больше 1 раза")