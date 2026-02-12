from Vector import Vector
from Matrix import Matrix

class Calculator:

    def check(self, matrix):
        strict = False
        for i in range(len(matrix)):
            summ = sum(abs(matrix[i][j]) for j in range(len(matrix)) if i != j)
            if abs(matrix[i][i]) > summ:
                strict = True
            if abs(matrix[i][i] < summ):
                return False
        return strict

    def permutate_rows(self, matrix, vector, isTransponate):
        max_pos = set()
        for i in range(len(matrix)):
            if (matrix[i].count(max(matrix[i])) > 1):
                return matrix, vector
            max_pos.add(matrix[i].index(max(matrix[i])))
        if len(max_pos) != len(matrix):
            return matrix, vector
        
        result_matrix = Matrix([
            [0 for _ in range(len(matrix))]
            for _ in range(len(matrix))
        ])
        result_vector = Vector([0] * len(vector))

        for i in range(len(matrix)):
            pos = matrix[i].index(max(matrix[i]))
            result_matrix[pos] = matrix[i]
            if not isTransponate: 
                result_vector[pos] = vector[i]
            else:
                result_vector[pos] = vector[pos]
        
        return result_matrix, result_vector

    
    def repair(self, matrix, vector):
        if self.check(matrix):
            return matrix, vector
        
        matrix, vector = self.permutate_rows(matrix, vector, False)
        if (self.check(matrix)):
            return matrix, vector
        
        matrix, vector = self.permutate_rows(matrix.transponate(), vector, True)

        return matrix.transponate(), vector
        
    
    def make_c(self, matrix):
        result = Matrix([
            [0 for _ in range(len(matrix))]
            for _ in range(len(matrix))
        ])
        for i in range(len(matrix)):
            for j in range(len(matrix)):
                if i == j:
                    result[i][j] = 0
                else:
                    result[i][j] = -matrix[i][j] / matrix[i][i]
        return result
    
    def make_d(self, vector, matrix):
        result = Vector([0] * len(vector))
        for i in range(len(vector)):
            result[i] = vector[i] / matrix[i][i]
        return result

    def calc(self, matrix_a, vector_b, eps):

        matrix_a, vector_b = self.repair(matrix_a, vector_b)

        if not self.check(matrix_a):
            return Vector([-1] * len(vector_b)), False
                
        matrix_c = self.make_c(matrix_a)
        vector_d = self.make_d(vector_b, matrix_a)

        norm = float('-inf')
        for i in range(len(matrix_c)):
            summ = sum(map(lambda x: abs(x), matrix_c[i]))
            norm = max(norm, summ)                
        
        prev = vector_d
        k = 0
        
        while True:
            cur = matrix_c * prev + vector_d

            error_vec = cur.diff(prev)
            
            if error_vec.norm() < eps:
                return cur, k, norm, error_vec
            
            prev = cur
            k += 1
