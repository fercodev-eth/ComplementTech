#Calculadora
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y
def power(x, y):
    return x ** y
print("La suma es:", add(a, b))
print("La resta es:", subtract(a, b))
print("La multiplicación es:", multiply(a, b))
print("La división es:", divide(a, b))
print("La potencia es:", power(a, b))