from Calculator import Calculator
from Reader import Reader
from Generator import Generator

def print_results(res):
    ans_vec = res[0]
    if (ans_vec.numbers == [-1] * len(ans_vec)):
        print("Не удалось достичь диагонального преобладания.")
        return
    print("Норма матрицы:", res[2])
    print("Вектор неизвестных:")
    for i in range(len(res[0])):
        print(f"x_{i+1} = {res[0].numbers[i]}")
    print("Количество итераций:", res[1])
    print("Вектор погрешностей:")
    for i in range(len(res[3])):
        print(f"err_{i+1} = {res[3].numbers[i]}")

reader = Reader()
generator = Generator()
calculator = Calculator()

while True:
    query = input("ВычМат lab №1:\nВвод с клавиатуры - 1, из файла - 2, генерация - 3\n")
    
    match query:
        case '1':
            matrix, vector, eps = reader.read_from_console()
            res = calculator.calc(matrix, vector, eps)
            print_results(res)

        case '2':
            matrix, vector, eps, success = reader.read_from_file()
            if success:
                res = calculator.calc(matrix, vector, eps)
                print_results(res)

        case '3':
            n, eps = reader.read_for_generator()
            matrix, vector = generator.generate(n)
            res = calculator.calc(matrix, vector, eps)
            print_results(res)

        case _:
            print("Неверная команда, повторите попытку...")