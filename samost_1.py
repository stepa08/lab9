garage = dict()  # Пустой словарь товаров


while True:  # Бесконечный цикл меню
    print("1: добавить товар и количество")
    print("2: удалить товар")
    print("3: обновить количество")
    print("4: показать содержимое")
    print("5: выйти")

    try: 
        choice = int(input())  # Считываем выбор
    except:
        print("выбор неправильный")
        continue  # Повторяем цикл

    if choice == 1:
        garage[input()] = "не добавлено"  

    elif choice == 2:
        try:
            del garage[input()]  # Удаляем товар
        except:
            print("не получилось, попробуй заново")
            continue

    elif choice == 3:
        try:
            key = input()  # Название товара
            del garage[key] 
            garage[key] = input()  # Новое значение
        except:
            print("что-то пошло не так")
            continue

    elif choice == 4:
        for product, value in garage.items():  # Перебираем товары
            print(f"{product}: {value}")  # Выводим пару

    elif choice == 5:
        break  # Выход из цикла