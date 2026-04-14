import re


def input_check_for_e(description):
    """Prompts for a precision (epsilon) and checks that the number is between 0 and 1."""
    pattern = r"^-?\d*[.,]?\d+([eE][-+]?\d+)?$"
    while True:
        value = input(description)
        value = value.replace(",", ".")
        if re.match(pattern, value):
            res = float(value)
            if res < 1 and res > 0:
                return res
            else:
                print("❌ The value is not in the range: 0 < value < 1")
        else:
            print("❌ Incorrect input type")


def input_check_for_x(description):
    """Prompts for interval borders and checks that |value| < 1 for each."""
    pattern = r"^-?\d*[.,]?\d+([eE][-+]?\d+)?$"
    print(description)
    while True:
        left_value = input("Enter interval start (|value| < 1):\n").replace(",", ".")
        if not re.match(pattern, left_value):
            print("❌ Incorrect input type for interval start")
            continue

        right_value = input("Enter interval end (|value| < 1):\n").replace(",", ".")
        if not re.match(pattern, right_value):
            print("❌ Incorrect input type for interval end")
            continue

        left_border = float(left_value)
        right_border = float(right_value)
        if abs(left_border) < 1 and abs(right_border) < 1:
            return left_border, right_border

        print("❌ The values are not in the range: |value| < 1")
