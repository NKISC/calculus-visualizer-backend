from typing import Any, Union

from sympy import diff, Symbol

from app.math_engine.parser import parse_expression


def compute_divergence(vector_field: Union[list[str], str], variables: list[str]) -> Any:
    if isinstance(vector_field, str):  # 提示：请以LaTeX格式输入！
        components = [parse_expression(c.strip()) for c in vector_field.split(",")]
    else:
        components = [parse_expression(c) for c in vector_field]
    if len(components) != len(variables):
        raise ValueError(
            f"The number of vectors does not match the number of variables"
        )
    symbols = [Symbol(v) for v in variables]
    divergence = 0
    for i, comp in enumerate(components):
        divergence += diff(comp, symbols[i])
    return divergence


def compute_divergence_at_point(
        vector_field: Union[list[str], str],
        variables: list[str],
        point: dict[str, float]
) -> float:
    div = compute_divergence(vector_field, variables)
    symbols = [Symbol(v) for v in variables]
    subs_dict = {symbols[i]: point[var] for i, var in enumerate(variables)}

    result = div.subs(subs_dict)
    if result.is_number:
        return float(result)
    return result
