"""
Модульні тести для функції transpose_matrix (Лабораторна робота № 13, Варіант 11).
"""
import unittest

try:
    from src.lab13 import transpose_matrix
except ImportError:
    from lab13 import transpose_matrix


class TestTransposeMatrix(unittest.TestCase):
    """Набір тестів для перевірки транспонування матриць різного розміру."""

    def test_square_matrix(self):
        """Перевірка транспонування квадратної матриці 3x3."""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9],
        ]
        expected = [
            [1, 4, 7],
            [2, 5, 8],
            [3, 6, 9],
        ]
        self.assertEqual(transpose_matrix(matrix), expected)

    def test_rectangular_matrix(self):
        """Перевірка транспонування прямокутної матриці 2x3 у 3x2."""
        matrix = [
            [10, 20, 30],
            [40, 50, 60],
        ]
        expected = [
            [10, 40],
            [20, 50],
            [30, 60],
        ]
        result = transpose_matrix(matrix)
        self.assertEqual(result, expected)
        self.assertEqual(len(result), 3)
        self.assertEqual(len(result[0]), 2)

    def test_single_row_and_single_column(self):
        """Перевірка матриці-рядка (1x4) та матриці-стовпця (3x1)."""
        row_matrix = [[1, 2, 3, 4]]
        self.assertEqual(transpose_matrix(row_matrix), [[1], [2], [3], [4]])

        col_matrix = [[5], [6], [7]]
        self.assertEqual(transpose_matrix(col_matrix), [[5, 6, 7]])

    def test_empty_and_single_element_matrix(self):
        """Перевірка порожньої матриці та матриці 1x1."""
        self.assertEqual(transpose_matrix([]), [])
        self.assertEqual(transpose_matrix([[]]), [])
        self.assertEqual(transpose_matrix([[99]]), [[99]])

    def test_double_transpose_returns_original(self):
        """Подвійне транспонування має повертати початкову матрицю."""
        original = [[1, -2, 3], [0, 5, -6]]
        self.assertTrue(transpose_matrix(transpose_matrix(original)) == original)
        self.assertFalse(transpose_matrix(original) == original)

    def test_irregular_rows_raise_value_error(self):
        """Перевірка генерації ValueError для рядків різної довжини."""
        bad_matrix = [[1, 2, 3], [4, 5]]
        with self.assertRaises(ValueError):
            transpose_matrix(bad_matrix)

    def test_invalid_input_raises_type_error(self):
        """Перевірка генерації TypeError для некоректних типів вхідних даних."""
        with self.assertRaises(TypeError):
            transpose_matrix("не матриця")
        with self.assertRaises(TypeError):
            transpose_matrix([1, 2, 3])


if __name__ == '__main__':
    unittest.main()
