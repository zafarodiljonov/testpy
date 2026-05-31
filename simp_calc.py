def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y if y != 0 else "Error! Division by zero."

print("1.Add, 2.Sub, 3.Mul, 4.Div")
choice = input("Enter choice (1-4): ")

if choice in ('1', '2', '3', '4'):
    try:
        n1 = float(input("Num1: "))
        n2 = float(input("Num2: "))
        ops = {'1': add, '2': subtract, '3': multiply, '4': divide}
        print("Result:", ops[choice](n1, n2))
    except ValueError:
        print("Invalid input numbers.")
else:
    print("Invalid choice.")