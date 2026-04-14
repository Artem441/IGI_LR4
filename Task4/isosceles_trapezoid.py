from figure_color import Color, FigureColor
from geometric_figure import GeometricFigure
from paint_and_save_figure import FigureDemonstration


class IsoscelesTrapezoid(GeometricFigure,FigureDemonstration):
    def __init__(self, name: str, a, b, h, color: Color | str) -> None:
        """Initialize trapezoid dimensions, color, and area."""
        super().__init__(name)
        self.a = float(a)
        self.b = float(b)
        self.h = float(h)
        if self.a > self.b:
            self.a, self.b = self.b, self.a
        figure_color = FigureColor(color)
        self.color = figure_color.color
        self._square = self.find_square(self.a, self.b, self.h)  

    def get_figure_name(self) -> str:
        """Print and return the figure name."""
        print(f"название фигуры -> {self.name}\n")
        return self.name

    def find_square(self, a: float , b: float, h: float) -> float:
        """Calculate and return trapezoid area."""
        super().find_square(a, b, h)
        self._square = ((a + b) / 2) * h
        return self._square

    def print_info(self):
        """Print full information about the trapezoid."""
        print(
            """Информация о фигуре:\n
            название -> {}\n
            основание a -> {}\n
            основание b -> {}\n
            высота h -> {}\n
            площадь -> {}\n
            цвет -> {}\n""".format(
                self.name, self.a, self.b, self.h, self._square, self.color
            )
        )
