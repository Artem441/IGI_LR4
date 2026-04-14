import matplotlib.pyplot as plt
import numpy as np
from entities import ApproximationResult


class Plots:
    @staticmethod
    def create_plot(dots: list[ApproximationResult]) -> None:
        if not dots:
            return

        x = np.array([d.x for d in dots], dtype=float)
        y_exact = np.array([d.f_math for d in dots], dtype=float)
        y_series = np.array([d.f_sum for d in dots], dtype=float)
        deviations = np.abs(y_series - y_exact)

        i_max = int(np.argmax(deviations))
        i_min = int(np.argmin(deviations))

        fig, ax = plt.subplots(figsize=(10, 6))

        ax.plot(
            x, y_exact, color="blue", linewidth=2, label="ln(1+x) — точное значение"
        )
        ax.plot(x, y_series, color="red", linewidth=1, label="Сумма ряда (приближение)")

        ax.set_title("Сравнение частичной суммы ряда c ln(1+x) на заданном интервале")
        ax.set_xlabel("x")
        ax.set_ylabel("y")

        ax.spines["left"].set_position("zero")  # ось Y через x=0
        ax.spines["bottom"].set_position("zero")  # ось X через y=0
        ax.spines["right"].set_visible(False)  # убрать правую рамку
        ax.spines["top"].set_visible(False)  # убрать верхнюю рамку

        ax.grid(True, linestyle=":", alpha=0.6)
        ax.legend(loc="best")

        def annotate_extreme(
            idx: int, title: str, offset_xy: tuple[float, float]
        ) -> None:
            ax.annotate(
                f"{title}\n|ряд - f| = {deviations[idx]:.3e}\nx = {x[idx]:.4f}",
                xy=(float(x[idx]), float(y_series[idx])),
                xytext=offset_xy,
                textcoords="offset points",
                arrowprops=dict(arrowstyle="->", color="dimgray", lw=1.2),
                fontsize=9,
                bbox=dict(boxstyle="round,pad=0.35", facecolor="wheat", alpha=0.9),
            )

        annotate_extreme(i_max, "Максимальное отклонение", (50, 50))
        annotate_extreme(i_min, "Минимальное отклонение", (-95, -40))

        fig.tight_layout()
        plt.savefig("plot.png", dpi=150, bbox_inches="tight")
        plt.close(fig)
        print("График сохранён: plot.png")
        plt.show()
