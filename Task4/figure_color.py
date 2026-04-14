from enum import Enum

class Color(Enum):
    RED = "red"
    GREEN = "green"
    BLUE = "blue"
    YELLOW = "yellow"
    ORANGE = "orange"
    PURPLE = "purple"
    PINK = "pink"
    CYAN = "cyan"
    LIGHTBLUE = "lightblue"
    BLACK = "black"
    WHITE = "white"
    GRAY = "gray"

class FigureColor:
    def __init__(self, color: Color | str) -> None:
        """Initialize and validate figure color."""
        self.color = color  

    @property
    def color(self) -> Color:  
        """Return the current figure color."""
        return self._color

    @color.setter
    def color(self, value: Color | str) -> None:
        """Validate and set figure color from enum or string."""
        if isinstance(value, Color):
            self._color = value  
        elif isinstance(value, str):
            try:
                self._color = Color(value.lower().strip())
            except ValueError:
                valid = [c.value for c in Color]
                raise ValueError(f"Недопустимый цвет: '{value}'. Доступные: {valid}")
        else:
            raise TypeError("Цвет должен быть строкой или Color")