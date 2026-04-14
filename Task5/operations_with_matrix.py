import numpy as np
import pandas as pd


class MatrixOperations:
    def create_random_matrix(self, n: int, m: int):
        """Create a random integer matrix with shape n x m."""
        return np.random.randint(-10, 10, size=(n, m))

    def matrix_mean(self, matrix):
        """Calculate and print the mean of matrix elements."""
        result = np.mean(matrix)
        print(f"Mean value of all matrix elements: {result}")
        return result

    def matrix_median(self, matrix):
        """Calculate and print the median of matrix elements."""
        result = np.median(matrix)
        print(f"Median value of all matrix elements: {result}")
        return result

    def matrix_corrcoef(self, matrix):
        """Calculate and print the correlation coefficient matrix."""
        result = np.corrcoef(matrix)
        print(f"Correlation coefficient matrix:\n{result}")
        return result

    def matrix_var(self, matrix):
        """Calculate and print the variance of matrix elements."""
        result = np.var(matrix)
        print(f"Variance of matrix elements: {result}")
        return result

    def matrix_std(self, matrix):
        """Calculate and print the standard deviation of elements."""
        result = np.std(matrix)
        print(f"Standard deviation of matrix elements: {result}")
        return result

    def min_sum_row(self, matrix):
        """Find and return the minimum row sum in matrix."""
        array_of_sum = np.array(np.sum(matrix, axis=1))
        res = np.min(array_of_sum)
        print(f"сумма элементов минимальной строки матрицы -> {res}")
        return res

    def correlation_of_odd_and_enen_indexes(self, matrix):
        """Compute correlation between values at odd/even index sums."""
        odd_elemens = list()
        even_elements = list()
        for i in range(matrix.shape[0]):
            for j in range(matrix.shape[1]):
                if (i + j) % 2 == 0:
                    even_elements.append(matrix[i, j])
                else:
                    odd_elemens.append(matrix[i, j])
        odd = np.array(odd_elemens)
        even = np.array(even_elements)

        min_len = min(len(odd), len(even))
        if min_len < 2:
            print("Недостаточно данных для расчета корреляции.")
            return None

        # Для матриц с нечетным числом элементов (например, 5x5)
        odd = odd[:min_len]
        even = even[:min_len]

        res = np.corrcoef(odd, even)
        coefficient = res[0, 1]
        print("Матрица корреляции:\n", res)
        print(
            f"Коэффициент корреляции между четными и нечетными индексами: {coefficient}"
        )
        return coefficient


class FunctionDemonstration:
    def create_array_numpy(self):
        """Create and print a NumPy array from nested lists."""
        data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        arr = np.array(data)
        print("NumPy array:\n", arr)
        return arr

    def create_array_pandas(self):
        """Create a DataFrame and return its values as NumPy array."""
        df = pd.DataFrame([[1, 2, 3], [4, 5, 6], [7, 8, 9]], columns=["A", "B", "C"])
        arr_from_df = df.values
        print("DataFrame:\n", df)
        print("DataFrame values (NumPy array):\n", arr_from_df)
        return arr_from_df

    def create_specific_arrays(self):
        """Demonstrate creation of common predefined NumPy arrays."""
        matrix_zeroes = np.zeros((6, 6))
        print("Zero matrix (all elements are 0):\n", matrix_zeroes)

        matrix_ones = np.ones((6, 6))
        print("Ones matrix (all elements are 1):\n", matrix_ones)

        matrix_full = np.full((6, 6), -1)
        print("Full matrix (all elements are -1):\n", matrix_full)

        matrix_eye = np.eye(6)
        print("Identity matrix (main diagonal is 1):\n", matrix_eye)

    def cross_section_and_indexing(self):
        """Show indexing and slicing operations on a sample matrix."""
        matrix = np.arange(1, 101).reshape(10, 10)
        print(
            f"Демонстрация работы с индексами и срезами на примере данной матрицы 10*10\n{matrix}"
        )

        print("Main diagonal elements (row index equals column index):")
        res_str = ""
        for i in range(matrix.shape[0]):
            for j in range(matrix.shape[1]):
                if i == j:
                    res_str += str(matrix[i, j])
                    res_str += " "
        print(res_str)

        matrix_second_row = matrix[1, :]
        print("Second row (index 1):")
        print(matrix_second_row)

        matrix_fifth_column = matrix[:, 4]
        print("Fifth column (index 4):")
        print(matrix_fifth_column)

        mid_of_matrix = matrix[4:7, 4:7]
        print("Central 3x3 slice (rows 4-6 and columns 4-6):")
        print(mid_of_matrix)

        odd_matrix = matrix[::2, ::2]
        print("Elements with step 2 for rows and columns (every second index):")
        print(odd_matrix)

        negative_indexing = matrix[-1, -1]
        print("Last element using negative indexing [-1, -1]:")
        print(negative_indexing)

    def element_functions(self):
        """Demonstrate elementwise and aggregate NumPy operations."""
        A = np.array([[1, 2], [3, 4]])
        B = np.array([[5, 6], [7, 8]])
        print("A:", A)
        print("B:", B)
        print("A + B:\n", A + B)  # поэлементно
        print("A * B:\n", A * B)  # поэлементно
        print("A @ B:\n", A @ B)  # матричное умножение
        print("A + 10:\n", A + 10)  # число к каждому элементу
        print("np.square(A):\n", np.square(A))
        print("np.sqrt(A):\n", np.sqrt(A))
        print("sum(A):", np.sum(A))
        print("mean(A):", np.mean(A))
