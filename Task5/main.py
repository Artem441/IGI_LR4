from operations_with_matrix import MatrixOperations, FunctionDemonstration
from input import input_check

"""
Matrix Processing and Statistics
Lab work №4 | Task №5
Title: NumPy matrix operations and statistical analysis
Version: 1.0
Developer: [Belchikov Artem Igorevich]
Date: [14.04.2026]
Description:
Demonstrates matrix creation, indexing, elementwise operations, and
basic statistical metrics for randomly generated matrices.
"""


def task5():
    """Run Task 5 demonstrations and interactive matrix menu."""
    mo = MatrixOperations()
    df = FunctionDemonstration()
    # а часть
    df.create_array_numpy()
    df.create_array_pandas()
    df.create_specific_arrays()
    df.cross_section_and_indexing()
    df.element_functions()
    # б часть
    while True:
        print("\nМеню:")
        print("1 - Создать новую случайную матрицу и продолжить")
        print("2 - Завершить программу")
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            rows, cols = input_check()
            matrix = mo.create_random_matrix(rows, cols)
            print(f"\nСлучайная матрица {rows}x{cols}:\n{matrix}")
            
            mo.matrix_mean(matrix)
            mo.matrix_median(matrix)
            mo.matrix_corrcoef(matrix)
            mo.matrix_var(matrix)
            mo.matrix_std(matrix)
            mo.min_sum_row(matrix)
            mo.correlation_of_odd_and_enen_indexes(matrix)
            print("Завершение программы.")
        elif choice == "2":
            print("Завершение программы.")
            break
        else:
            print("Некорректный пункт меню. Введите 1 или 2.")


if __name__ == "__main__":
    task5()