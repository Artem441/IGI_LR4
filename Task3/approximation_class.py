import math
import statistics
from typing import Any

import numpy as np
from entities import ApproximationResult
from plots import Plots


class ApproximationClass(Plots):
    @staticmethod
    def calculate_sum_of_series(
        x_left_border: float, x_right_border: float, epsilon: float
    ) -> list[ApproximationResult]:
        """
        Calculate the sum of the series ln(1+x) = x - x^2/2 + x^3/3 - x^4/4 + ... = Σ(-1)^(n+1) * x^n / n.

        Parameters:
        x (float): The argument for which the sum of the series will be sought
        e (float): Required accuracy of series decomposition.

        Returns:
        dictionary that incude: value of func, value of series, number of iterations
        """
        res = list[Any]()
        if x_left_border > x_right_border:
            tmp = x_left_border
            x_left_border = x_right_border
            x_right_border = tmp

        while x_left_border < x_right_border:
            x = x_left_border
            series_sum = 0
            func_value = math.log1p(x)
            for i in range(1, 501):
                cur_member = ((-1) ** (i - 1)) * (x**i / i)
                series_sum += cur_member
                if abs(series_sum - func_value) < epsilon:
                    res.append(
                        ApproximationResult(x, i, func_value, series_sum, epsilon)
                    )
                    break
            x_left_border += 0.05
        return res

    @staticmethod
    def mean(data: list[ApproximationResult]) -> float:
        """Среднее арифметическое"""
        list_of_sums = [sum.f_sum for sum in data]
        array_of_sums = np.array(list_of_sums)
        res = np.mean(array_of_sums)
        return float(res)

    @staticmethod
    def median(data: list[ApproximationResult]):
        """Медиана последовательности"""
        list_of_sums = [sum.f_sum for sum in data]
        array_of_sums = np.array(list_of_sums)
        res = np.median(array_of_sums)
        return float(res)

    @staticmethod
    def mode(data: list[ApproximationResult]):
        """Мода"""
        list_of_sums = [sum.f_sum for sum in data]
        array_of_sums = np.array(list_of_sums)
        res = statistics.mode(array_of_sums)
        return float(res)

    @staticmethod
    def variance(data: list[ApproximationResult]):
        """Дисперсия (выборочная)"""
        list_of_sums = [sum.f_sum for sum in data]
        array_of_sums = np.array(list_of_sums)
        res = np.var(array_of_sums)
        return float(res)

    @staticmethod
    def std(data):
        """Средне Квадратичное Отклонение(стандартное отклонение)"""
        list_of_sums = [sum.f_sum for sum in data]
        array_of_sums = np.array(list_of_sums)
        res = np.std(array_of_sums)
        return float(res)
