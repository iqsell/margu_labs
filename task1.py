def task1():
    with open('text.txt', 'r', encoding='utf-8') as file:
        content = file.read()

    total_chars = len(content)

    words = content.split()
    total_words = len(words)

    with open('text.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()
    total_lines = len(lines)

    # Вывод результатов
    print("Результаты анализа текста:")
    print(f"1) Общее количество символов: {total_chars}")
    print(f"2) Общее количество слов: {total_words}")
    print(f"3) Количество строк: {total_lines}")


task1()
