import random
from Matrix import Matrix
from Vector import Vector

class Generator:

    def generate(self, n):
        matrix_rows = []
        for i in range(n):
            one_row = [random.randint(0, 100) for _ in range(n)]
            matrix_rows.append(one_row)

        vector_row = [random.randint(0, 100) for _ in range(n)]

        print("Сгеренированная матрица:")
        for i in range(n):
            print(*matrix_rows[i])
        print("Сгенерированные свободные члены:", *vector_row)


        return Matrix(matrix_rows), Vector(vector_row)