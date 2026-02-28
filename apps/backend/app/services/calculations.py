from typing import Optional


def calculate_total(ca1: int, ca2: int, exam: int) -> int:
    """
    Calculate total score for a term.
    Total = CA1 + CA2 + Exam
    """
    return ca1 + ca2 + exam


def calculate_weighted_average(
    first_term_total: Optional[int],
    second_term_total: Optional[int],
    third_term_total: Optional[int],
) -> float:
    """
    Calculate final weighted average using:
    0.2 * First Term +
    0.3 * Second Term +
    0.5 * Third Term

    If any term is missing (None), treat it as 0.
    """

    first = first_term_total or 0
    second = second_term_total or 0
    third = third_term_total or 0

    weighted_average = (
        (0.2 * first) +
        (0.3 * second) +
        (0.5 * third)
    )

    return round(weighted_average, 2)