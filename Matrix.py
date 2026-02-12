from Vector import Vector

class Matrix:

    def __init__(self, rows):
        self.rows = [list(row) for row in rows]

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, i):
        return self.rows[i]

    def __setitem__(self, i, value):
        self.rows[i] = value
    
    def __mul__(self, vector):
        result = []
        for i in range(len(self)):
            s = 0
            for j in range(len(vector)):
                s += self.rows[i][j] * vector[j]
            result.append(s)
        return Vector(result)

    def transponate(self):
        result = Matrix([
            [0 for _ in range(len(self))]
            for _ in range(len(self))
        ])
        for i in range(len(self)):
            for j in range(len(self)):
                result[i][j] = self.rows[j][i]
        return result