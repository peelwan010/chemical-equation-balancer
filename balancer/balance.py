import re
from sympy import Matrix, lcm


def balance_equation(equation: str) -> str:
    if "->" not in equation:
        raise ValueError("Equation must contain '->'")

    left, right = equation.split("->")
    reactants = left.replace(" ", "").split("+")
    products = right.replace(" ", "").split("+")

    element_list = []
    element_matrix = []

    def add_to_matrix(element, row, count, side):
        if row == len(element_matrix):
            element_matrix.append([0] * len(element_list))

        if element not in element_list:
            element_list.append(element)
            for r in element_matrix:
                r.append(0)

        col = element_list.index(element)
        element_matrix[row][col] += count * side

    def find_elements(segment, row, multiplier, side):
        parts = re.split(r'([A-Z][a-z]?)', segment)
        i = 0
        while i < len(parts) - 1:
            i += 1
            if parts[i]:
                if i + 1 < len(parts) and parts[i + 1].isdigit():
                    add_to_matrix(parts[i], row, int(parts[i + 1]) * multiplier, side)
                    i += 1
                else:
                    add_to_matrix(parts[i], row, multiplier, side)

    def parse_compound(compound, row, side):
        segments = re.split(r'(\([A-Za-z0-9]*\)[0-9]*)', compound)
        for seg in segments:
            if not seg:
                continue
            if seg.startswith("("):
                inner, mult = re.split(r'\)([0-9]*)', seg)
                multiplier = int(mult) if mult else 1
                find_elements(inner[1:], row, multiplier, side)
            else:
                find_elements(seg, row, 1, side)

    for i, r in enumerate(reactants):
        parse_compound(r, i, 1)

    for i, p in enumerate(products):
        parse_compound(p, i + len(reactants), -1)

    matrix = Matrix(element_matrix).T
    matrix = matrix.row_insert(matrix.rows, Matrix([[0] * matrix.cols]))
    matrix = matrix.col_insert(matrix.cols, Matrix([0] * (matrix.rows - 1) + [1]))

    solution = matrix.nullspace()[0]
    multiple = lcm([v.q for v in solution])
    solution = multiple * solution

    if any(v < 0 for v in solution):
        solution = -solution

    coeffs = [int(c) for c in solution]

    def fmt(c, comp):
        return ("" if c == 1 else str(c)) + comp

    left_out = " + ".join(fmt(coeffs[i], reactants[i]) for i in range(len(reactants)))
    right_out = " + ".join(
        fmt(coeffs[i + len(reactants)], products[i])
        for i in range(len(products))
    )

    return f"{left_out} -> {right_out}"
