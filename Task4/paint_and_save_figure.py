from typing import Protocol

import matplotlib.pyplot as plt
from figure_color import Color
from matplotlib.patches import Polygon


class FigureProtocol(Protocol):
    a: float
    b: float
    h: float
    name: str
    color: Color


class FigureDemonstration:
    def paint_and_save_figure(self: FigureProtocol):
        """Draw the trapezoid and save the plot image."""

        points = [
            (-self.a / 2, self.h),
            (self.a / 2, self.h),
            (self.b / 2, 0),
            (-self.b / 2, 0),
        ]
        fig, ax = plt.subplots(figsize=(8, 6))
        trap = Polygon(
            points, closed=True, facecolor=self.color.value, edgecolor="black"
        )
        ax.add_patch(trap)

        ax.text(
            0,
            self.h + 1,
            f"трапеция - {self.name}",
            color="black",
            fontsize=12,
            ha="center",
            va="top",
        )

        ax.set_aspect("equal")
        ax.set_xlim(-self.b / 2 - 1, self.b / 2 + 1)
        ax.set_ylim(-1, self.h + 1)
        ax.grid(True, alpha=0.3)
        ax.set_title(
            f"Равнобедренная трапеция (основания {self.a} и {self.b}, высота {self.h})"
        )
        plt.savefig("trapezoid_plot.png")
        plt.show()
