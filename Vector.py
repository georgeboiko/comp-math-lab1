class Vector:

    def __init__(self, numbers):
        self.numbers = numbers

    def __len__(self):
        return len(self.numbers)
    
    def __add__(self, other):
        return Vector([
            self.numbers[i] + other.numbers[i] for i in range(len(self))
        ])
    
    def __getitem__(self, i):
        return self.numbers[i]
    
    def __setitem__(self, i, value):
        self.numbers[i] = value
    
    def norm(self):
        return max(abs(x) for x in self.numbers)
    
    def diff(self, other):
        return Vector([
            abs(self.numbers[i] - other.numbers[i])
            for i in range(len(self))
        ])
