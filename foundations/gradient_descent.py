# 2026-12-13 | Gradient Descent

class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:

        x = init

        for _ in range(iterations):

            # Calculate the derivative of f(x) = x²
            gradient = 2 * x

            # Update x in the opposite direction of the gradient
            x = x - learning_rate * gradient

        return round(x, 5)