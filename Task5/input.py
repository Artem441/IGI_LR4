def input_check() -> tuple[int, int]:
    """Read and validate matrix dimensions from user input."""
    while True:
        try:
            rows = int(input("Введите количество строк матрицы: ").strip())
            cols = int(input("Введите количество столбцов матрицы: ").strip())

            if rows <= 0 or cols <= 0:
                print("Ошибка: количество строк и столбцов должно быть больше 0.\n")
                continue

            return rows, cols
        except ValueError:
            print("Ошибка: введите целые числа.\n")