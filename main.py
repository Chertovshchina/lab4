from utils.statistics import calculate_average, find_min, find_max

test_numbers = [12.5, 18.0, 9.4, 21.1, 15.0]

print("Список чисел:", test_numbers)
print("Среднее:", calculate_average(test_numbers))
print("Минимум:", find_min(test_numbers))
print("Максимум:", find_max(test_numbers))

if __name__ == "__main__":
    main()