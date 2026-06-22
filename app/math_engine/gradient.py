import sympy
from app.math_engine.derivative import compute_derivative


def compute_gradient(expression: str, variables: list[str]) -> list[sympy.Expr | sympy.nan]:
    return [compute_derivative(expression, variable) for variable in variables]
