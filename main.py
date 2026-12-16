from pathlib import Path
from utils.reader import read_numbers
from utils.statistics import validate_numbers, calculate_average, find_min, find_max


def main():
    base_dir = Path.cwd()
    data_file = base_dir / "data" / "measurements.txt"

    numbers = read_numbers(data_file)
    try:
        validate_numbers(numbers)
        print("Измерения из файла:", numbers)
        print("Среднее:", calculate_average(numbers))
        print("Минимум:", find_min(numbers))
        print("Максимум:", find_max(numbers))
    except ValueError as error:
        print("Ошибка проверки данных:", error)


if __name__ == "__main__":
    main()

