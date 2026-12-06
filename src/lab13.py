"""
Лабораторна робота № 13. Написання тестів з використанням unittest.
Варіант 11: Матриці — функція транспонування матриці (списку списків).
"""


def transpose_matrix(matrix):
    """
    Транспонує матрицю (перетворює рядки на стовпці, а стовпці на рядки).

    Args:
        matrix (list[list]): Двовимірний список однакової довжини рядків.

    Returns:
        list[list]: Транспонована матриця.

    Raises:
        TypeError: Якщо вхідні дані або рядки не є списками.
        ValueError: Якщо рядки матриці мають різну довжину.
    """
    if not isinstance(matrix, list):
        raise TypeError("Матриця повинна бути списком списків.")

    if len(matrix) == 0:
        return []

    for row in matrix:
        if not isinstance(row, list):
            raise TypeError("Кожен рядок матриці повинен бути списком.")

    cols_count = len(matrix[0])
    for row in matrix:
        if len(row) != cols_count:
            raise ValueError("Усі рядки матриці повинні мати однакову довжину.")

    if cols_count == 0:
        return []

    rows_count = len(matrix)
    transposed = []
    for col_idx in range(cols_count):
        new_row = []
        for row_idx in range(rows_count):
            new_row.append(matrix[row_idx][col_idx])
        transposed.append(new_row)

    return transposed
