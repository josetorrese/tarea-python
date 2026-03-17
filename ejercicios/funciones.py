import math

# a) h) Suma de dos números
def add_two_numbers(a, b):
    return a + b

print("Suma:", add_two_numbers(5, 3))

# b) i) Área del círculo
def area_del_circulo(radio):
    return math.pi * radio ** 2

print("Área círculo (r=7):", round(area_del_circulo(7), 2))

# c) j) Sumar argumentos arbitrarios con validación
def add_all_nums(*args):
    for elemento in args:
        if not isinstance(elemento, (int, float)):
            return "Error: todos los elementos deben ser numéricos."
    return sum(args)

print("Suma todos:", add_all_nums(1, 2, 3, 4, 5))
print("Suma con error:", add_all_nums(1, 'dos', 3))

# d) k) Conversión Celsius a Fahrenheit
def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

print("100°C en °F:", convert_celsius_to_fahrenheit(100))

# e) l) Ecuación cuadrática
def solve_quadratic_eqn(a, b, c):
    discriminante = b**2 - 4*a*c
    if discriminante > 0:
        x1 = (-b + math.sqrt(discriminante)) / (2*a)
        x2 = (-b - math.sqrt(discriminante)) / (2*a)
        return f"Dos soluciones: x1={round(x1,4)}, x2={round(x2,4)}"
    elif discriminante == 0:
        x = -b / (2*a)
        return f"Una solución: x={round(x,4)}"
    else:
        return "Sin soluciones reales"

print("Cuadrática (1,-3,2):", solve_quadratic_eqn(1, -3, 2))

# f) m) Imprimir lista
def print_list(lista):
    for elemento in lista:
        print(elemento)

print("Lista:")
print_list(['Python', 'Redes', 'Ciberseguridad'])

# g) n) Invertir lista con bucles
def lista_inversa(arr):
    resultado = []
    for i in range(len(arr) - 1, -1, -1):
        resultado.append(arr[i])
    return resultado

print("Lista inversa:", lista_inversa([1, 2, 3, 4, 5]))