def read_numbers(file_path):
    numbers = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                clean_line = line.strip()
                if not clean_line:
                    continue
                try:
                    numbers.append(float(clean_line))
                except ValueError:
                    print(f"Ошибка преобразования в строке {line_num}: '{clean_line}' не является числом")
    except FileNotFoundError:
        print(f"Ошибка: файл '{file_path}' не найден.")
    return numbers
