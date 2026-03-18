def main():
    # Запрашиваем ввод у пользователя
    user_input = input().split()
    if len(user_input) < 2:
        return
        
    start = int(user_input[0])
    end = int(user_input[1])

    a, b = 0, 1
    result = []

    # Используем цикл для генерации чисел Фибоначчи
    while a <= end:
        if a >= start:
            # Исключаем дублирование единицы
            if not result or result[-1] != a:
                result.append(a)
                
        # Шаг последовательности
        a, b = b, a + b

    # Проверка и вывод результата
    if not result:
        print("В заданном диапазоне нет чисел Фибоначчи")
    else:
        print(" ".join(map(str, result)))

if __name__ == "__main__":
    main()
