from pathlib import Path
from utils.reader import read_numbers
from utils.statistics import calculate_average, find_min, find_max


def main():
    base_dir = Path.cwd()
    print("Текущий рабочий каталог:", base_dir)

    data_file = base_dir / "data" / "measurements.txt"
    logs_dir = base_dir / "logs"

    logs_dir.mkdir(exist_ok=True)
    print("Файл measurements.txt существует:", data_file.exists())

    numbers = read_numbers(data_file)
    print("Измерения из файла:", numbers)
    print("Среднее:", calculate_average(numbers))
    print("Минимум:", find_min(numbers))
    print("Максимум:", find_max(numbers))


if __name__ == "__main__":
    main()
