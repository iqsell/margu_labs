def task3():
    try:

        with open('history.txt', 'r', encoding='utf-8') as file:
            events = file.readlines()

        century = int(input("Введите век (например, 19 для XIX века): "))

        start_year = (century - 1) * 100 + 1
        end_year = century * 100

        print(f"\nСобытия в {century} веке (годы с {start_year} по {end_year}):")

        found_events = False

        for event in events:
            event = event.strip()
            if not event:
                continue

            try:
                year_str = event.split(':')[0]
                year = int(year_str)

                if start_year <= year <= end_year:
                    print(event)
                    found_events = True
            except (ValueError, IndexError):
                continue

        if not found_events:
            print("Событий в указанном веке не найдено.")

    except FileNotFoundError:
        print("Файл 'history.txt' не найден.")
    except ValueError:
        print("Пожалуйста, введите корректное число для века.")


# Запуск задания 3
task3()
