def task2():
    biblio = []

    print("Введите названия книг для вашей библиотеки.")
    print("Для завершения введите 'стоп'")

    while True:
        book = input("Введите название книги: ").strip()

        if book.lower() == 'стоп':
            break

        if book:
            biblio.append(book)
            print(f"Книга '{book}' добавлена в библиотеку.")

    # Запись в файл
    with open('my_books.txt', 'w', encoding='utf-8') as file:
        for book in biblio:
            file.write(book + '\n')

    print(f"\nБиблиотека сохранена в файл 'my_books.txt'")
    print(f"Всего книг в библиотеке: {len(biblio)}")


task2()
