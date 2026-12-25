words = ["яблоко", "книга", "погода", "ноутбук", "город", "музыка"]

def batch_generator(iterables, size):
    batch = []  # Пустой список батча
    for item in iterables:  # Перебираем элементы
        batch.append(item)  # Добавляем в батч
        if len(batch) == size:  # Батч заполнен?
            yield batch  # Отдаём батч
            batch = []  # Очищаем батч
    if batch:  # Остались элементы?
        yield batch  # Отдаём последний батч


for word in batch_generator(words, 2):  # Перебираем батчи по 2
    print(word)  # Выводим батч