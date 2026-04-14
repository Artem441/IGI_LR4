from approximation_class import ApproximationClass
from entities import ApproximationResult
from input_check import input_check_for_e, input_check_for_x


def _print_results_table(dots: list[ApproximationResult]) -> None:
    if not dots:
        print("\n Ни для одного x не удалось достичь точности на 1..500 итерациях.\n")
        return

    headers = ("x", "n", "f_math", "f_sum", "abs_error", "epsilon")
    rows: list[tuple[str, ...]] = []
    for d in dots:
        abs_error = abs(d.f_sum - d.f_math)
        rows.append(
            (
                f"{d.x:.4f}",
                str(d.n),
                f"{d.f_math:.10f}",
                f"{d.f_sum:.10f}",
                f"{abs_error:.3e}",
                f"{d.epsilon:.3e}",
            )
        )

    col_widths = [
        max(len(headers[i]), *(len(r[i]) for r in rows)) for i in range(len(headers))
    ]

    def fmt_row(values: tuple[str, ...]) -> str:
        return " | ".join(values[i].rjust(col_widths[i]) for i in range(len(values)))

    print("\n--------------------------- RESULTS (all x) ---------------------------")
    print(fmt_row(headers))
    print("-+-".join("-" * w for w in col_widths))
    for r in rows:
        print(fmt_row(r))
    print("-" * (sum(col_widths) + 3 * (len(col_widths) - 1)))


def _print_statistics(dots: list[ApproximationResult]) -> None:
    if not dots:
        return

    mean = ApproximationClass.mean(dots)
    median = ApproximationClass.median(dots)
    mode = ApproximationClass.mode(dots)
    variance = ApproximationClass.variance(dots)
    std = ApproximationClass.std(dots)

    print("\n------------------------------- STATS --------------------------------")
    print(f"Count (points): {len(dots)}")
    print(f"Mean(f_sum):     {mean:.10f}")
    print(f"Median(f_sum):   {median:.10f}")
    print(f"Mode(f_sum):     {mode:.10f}")
    print(f"Variance(f_sum): {variance:.10f}")
    print(f"Std(f_sum):      {std:.10f}")
    print("-" * 72)
    ApproximationClass.create_plot(dots)


def business_function():
    """Performs a full calculation cycle: requests and validates interval and epsilon,
    calculates the sum of the series, and outputs a final dictionary with the results.
    """
    while True:
        input_str = input(menu())
        num = float(input_str)
        match num:
            case 1:
                x_left_border, x_right_border = input_check_for_x(
                    "Enter 2 numbers for the interval where calculations will be performed.\n"
                    "First number is interval start, second number is interval end."
                )
                epsilon = input_check_for_e(
                    "Enter precision (e.g., 10e-3 or 0.001): \n"
                )
                res = ApproximationClass.calculate_sum_of_series(
                    x_left_border, x_right_border, epsilon
                )
                _print_results_table(res)
                _print_statistics(res)
            case 2:
                break


def menu() -> str:
    menu = "------------------------------MENU------------------------------\n"
    menu += "1 - запустить задание\n"
    menu += "2 - завершить программу\n"

    return menu
