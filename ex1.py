text = input()

# Очистка текста
words = text.lower().replace(".", "").replace(",", "").split()

if not words:  # Проверка на пустой ввод
    print("Текст пустой")
else:
    # Словарь частот
    word_freq = {word: words.count(word) for word in set(words)}

    # Поиск максимума
    most_common = max(word_freq, key=word_freq.get)

    print(f"Словарь частот: {word_freq}")
    print(f"Самое частое: {most_common} ({word_freq[most_common]} раз)")