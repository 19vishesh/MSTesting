def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y if y != 0 else "Error! Division by zero."

while True:
    print("\n--- Python Calculator ---")
    op = input("Enter operator (+, -, *, /) or 'quit': ").lower()
    if op == 'quit': break
    if op in ('+', '-', '*', '/'):
        try:
            n1 = float(input("First number: "))
            n2 = float(input("Second number: "))
            if op == '+': print("Result:", add(n1, n2))
            elif op == '-': print("Result:", subtract(n1, n2))
            elif op == '*': print("Result:", multiply(n1, n2))
            elif op == '/': print("Result:", divide(n1, n2))
        except ValueError: print("Invalid number input.")
    else: print("Invalid operator.")
