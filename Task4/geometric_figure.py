from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    def __init__(self,name:str) -> None:
        """Initialize common geometric figure fields."""
        self.name=name
        self._square = 0
        print("создание геометрической фигуры\n")

    @abstractmethod
    def find_square(self,*args,**kvargs)->float:
        """Define interface for area calculation in subclasses."""
        print("определение площади\n")
