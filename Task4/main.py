from isosceles_trapezoid import IsoscelesTrapezoid

"""
Geometric Figure Processing
Lab work №4 | Task №4
Title: Isosceles trapezoid creation and visualization
Version: 1.0
Developer: [Belchikov Artem Igorevich]
Date: [14.04.2026]
Description:
Creates an isosceles trapezoid from user input, computes its area,
prints figure details, and visualizes it with saving to an image file.
"""


def task4():
    """Run the interactive Task 4 menu loop."""
    while True:
        try:
            tmp = input(
                "1 - Создание равнобедренной трапеции\n2 - Завершение программы\n"
            )
            tmp = tmp.strip()
            match tmp:
                case "1":
                    figure = initialize_figure()
                    print("Фигура успешно создана!\n")
                    figure.print_info()
                    figure.paint_and_save_figure()

                case "2":
                    print("завершение программы!")
                    break
        except TypeError:
            print("некоррентый тип данных для размерных параметров трапеции\n")
        except Exception:
            print("возникла ошибка, введите корректные занчения при инициализации:\n")


def initialize_figure() -> IsoscelesTrapezoid:
    """Read user input and create an isosceles trapezoid instance."""
    name = input("введите название для трапеции: ")
    a = input("введите целое или вещественное значение для 1-го основания трапеции: ")
    b = input("введите целое или вещественное значение для 2-го основания трапеции: ")
    h = input("введите целое или вещественное значение для высоты трапеции: ")
    color = input(
        "введите название цвета фигуры на английском(типо red, yellow, black, ...): "
    )
    return IsoscelesTrapezoid(name, a, b, h, color)


if __name__ == "__main__":
    task4()
