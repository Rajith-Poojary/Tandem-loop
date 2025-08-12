class Calculator:
    def __init__(self, a: float, b: float, operation: str):
        self.a = a
        self.b = b
        self.operation = operation.lower()

    def calculate(self):
        if self.operation == "add":
            return self.a + self.b
        elif self.operation == "subtract":
            return self.a - self.b
        elif self.operation == "multiply":
            return self.a * self.b
        elif self.operation == "divide":
            if self.b != 0:
                return self.a / self.b
            else:
                return "Error: Division by zero"
        else:
            return "Invalid operation"

c1 = Calculator(10.5, 5.2, "add")
print("Result:", c1.calculate())

c2 = Calculator(10.5, 5.2, "subtract")
print("Result:", c2.calculate())

c3 = Calculator(10.5, 5.2, "multiply")
print("Result:", c3.calculate())

c4 = Calculator(10.5, 5.2, "divide")
print("Result:",c4.calculate())