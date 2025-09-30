
# Entrada de datos
base = float(input("Ingrese la base: "))
altura = float(input("Ingrese la altura: "))

# Calcula el area de un Rectangulo
def AreaRectangulo(base, altura):
    area = base * altura
    return area

# Calcula el area de un Triangulo
def AreaTriangulo(base, altura):
    area = (base * altura) / 2
    return area

print("El área del rectángulo es:", AreaRectangulo(base, altura))
print("El área del triángulo es:", AreaTriangulo(base, altura))
