from Matrix import Matrix
from Vector import Vector

class Reader:

    def safe_input(self, func, req_len=0):
        while True:
            try:
                val = func()
                if req_len != 0 and len(val) != req_len:
                    raise ValueError()
                return val
            except ValueError:
                print("Неверный ввод! Повторите попытку...")

    def read_from_console(self):
        n = self.safe_input(lambda: int(input("Введите размер матрицы коэффицентов СЛАУ:\n")), 0)

        print("Введите матрицу коэффицентов СЛАУ:")
        matrix_rows = []
        for i in range(n):
            one_row = self.safe_input(lambda: list(map(float, input().replace(",", ".").split())), n)
            matrix_rows.append(one_row)

        vector_row = self.safe_input(lambda: list(map(float, input("Введите столбец свободных членов (в 1 строку):\n").replace(",", ".").split())), n)

        eps = self.safe_input(lambda: float(input("Введите eps:\n").replace(",", ".")), 0)

        return Matrix(matrix_rows), Vector(vector_row), eps
    
    def read_from_file(self):
        filename = self.safe_input(lambda: input("Введите имя файла:\n"), 0)
        try:
            with open(filename, "r") as f:
                n = int(f.readline())

                matrix_rows = []
                for i in range(n):
                    one_row = list(map(float, f.readline().replace(",", ".").split()))
                    matrix_rows.append(one_row)

                vector_row = list(map(float, f.readline().replace(",", ".").split()))

                eps = float(f.readline().replace(",", "."))

            return Matrix(matrix_rows), Vector(vector_row), eps, True
        except ValueError:
            print("В файле введены некорректные значения!")
            return Matrix([]), Vector([]), 0, False
        except FileNotFoundError:
            print("Неверное имя файла!")
            return Matrix([]), Vector([]), 0, False
        
    def read_for_generator(self):
        n = self.safe_input(lambda: int(input("Введите размерность матрицы:\n")), 0)
        eps = self.safe_input(lambda: float(input("Введите eps:\n").replace(",", ".")), 0)

        return n, eps
