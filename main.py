from pathlib import Path
from utils.reader import read_numbers
from utils.statistics import calculate_average, find_min, find_max


def main():
    base_dir = Path.cwd()
    data_file = base_dir / "data" / "measurements.txt"

    numbers = read_numbers(data_file)
    if numbers:
        print("Измерения из файла:", numbers)
        print("Среднее:", calculate_average(numbers))
        print("Минимум:", find_min(numbers))
        print("Максимум:", find_max(numbers))


if __name__ == "__main__":
    main()
