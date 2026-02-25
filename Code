class MatrixXOR:
    def execute(self):
        try:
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
            rows = len(A)
            cols = len(A[0])
            if rows != len(B) or cols != len(B[0]):
                raise ValueError("Матриці мають різний розмір")

            for i in range(rows):
                for j in range(cols):
                    if not (0 <= A[i][j] <= 255 and 0 <= B[i][j] <= 255):
                        raise ValueError("Елементи матриць повинні бути типу byte (0–255)")

            C = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    row.append(A[i][j] ^ B[i][j])
                C.append(row)

            print("Матриця C = A XOR B:")
            for row in C:
                print(row)

            sum_max = 0
            for row in C:
                sum_max += max(row)

            print("\nСума найбільших елементів кожного рядка матриці C:", sum_max)

        except ValueError as ve:
            print("Помилка значень:", ve)
        except TypeError as te:
            print("Помилка типів даних:", te)
        except Exception as e:
            print("Невідома помилка:", e)

if __name__ == "__main__":
    obj = MatrixXOR()
    obj.execute()
