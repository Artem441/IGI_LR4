from dataclasses import dataclass


@dataclass
class ApproximationResult:
    x: float
    n: int
    f_math: float
    f_sum: float
    epsilon: float

    def __repr__(self):
        return f"x: {self.x}, n: {self.n}, f_math: {self.f_math}, f_sum: {self.f_sum}, epsilon: {self.epsilon}"

    def __str__(self):
        return f"x: {self.x}, n: {self.n}, f_math: {self.f_math}, f_sum: {self.f_sum}, epsilon: {self.epsilon}"

    def __eq__(self, other):
        return (
            self.x == other.x
            and self.n == other.n
            and self.f_math == other.f_math
            and self.f_sum == other.f_sum
            and self.epsilon == other.epsilon
        )

    def __ne__(self, other):
        return not self.__eq__(other)
