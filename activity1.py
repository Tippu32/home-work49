#solve a mathematical problem using object-oriented programming
class MathProblem:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b != 0:
            return self.a / self.b
        else:
            return "Cannot divide by zero"
# Example usage
problem = MathProblem(10, 5)
print("Addition:", problem.add())
print("Subtraction:", problem.subtract())
print("Multiplication:", problem.multiply())
print("Division:", problem.divide())