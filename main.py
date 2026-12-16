import json
import logging
from pathlib import Path
from utils.reader import read_numbers
from utils.statistics import validate_numbers, calculate_average, find_min, find_max

def main():
    base_dir = Path.cwd()
    config_path = base_dir / "config.json"

    with open(config_path, "r", encoding="utf-8") as config_file:
        config = json.load(config_file)

    log_file = base_dir / config["log_file"]
    log_file.parent.mkdir(exist_ok=True)

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )

    logging.info("Запуск программы")

    data_file = base_dir / config["input_file"]
    numbers = read_numbers(data_file)

    try:
        validate_numbers(numbers)
        logging.info(f"Успешное чтение файла '{data_file}'. Прочитано значений: {len(numbers)}")

        print("Измерения из файла:", numbers)
        print("Количество значений:", len(numbers))
        print("Среднее:", calculate_average(numbers))
        print("Минимум:", find_min(numbers))
        print("Максимум:", find_max(numbers))
    except ValueError as error:
        print("Ошибка проверки данных:", error)
        logging.error(f"Ошибка проверки данных: {error}")

    logging.info("Завершение программы")

if __name__ == "__main__":
    main()
