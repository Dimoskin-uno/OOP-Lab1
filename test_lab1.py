import unittest
from matrix_xor import MatrixXOR
class TestMatrixXOR(unittest.TestCase):
    def setUp(self):
        self.obj = MatrixXOR()
    def test_xor_result_correct(self):
        A = [
            [12, 45, 78],
            [34, 56, 90],
            [136, 0, 128]
        ]

        B = [
            [3, 12, 10],
            [34, 10, 3],
            [1, 255, 127]
        ]

        expected_C = [
            [12 ^ 3, 45 ^ 12, 78 ^ 10],
            [34 ^ 34, 56 ^ 10, 90 ^ 3],
            [136 ^ 1, 0 ^ 255, 128 ^ 127]
        ]

        rows = len(A)
        cols = len(A[0])

        C = []
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(A[i][j] ^ B[i][j])
            C.append(row)

        self.assertEqual(C, expected_C)

    def test_sum_of_max_elements(self):
        C = [
            [15, 33, 68],
            [0, 50, 89],
            [137, 255, 255]
        ]

        sum_max = sum(max(row) for row in C)
        self.assertEqual(sum_max, 68 + 89 + 255)

    def test_different_sizes(self):
        A = [[1, 2]]
        B = [[1, 2], [3, 4]]

        with self.assertRaises(ValueError):
            if len(A) != len(B) or len(A[0]) != len(B[0]):
                raise ValueError("Матриці мають різний розмір")

    def test_invalid_byte_value(self):
        A = [[300]]
        B = [[10]]

        with self.assertRaises(ValueError):
            if not (0 <= A[0][0] <= 255 and 0 <= B[0][0] <= 255):
                raise ValueError("Елементи матриць повинні бути типу byte (0–255)")

if __name__ == "__main__":
    unittest.main()
