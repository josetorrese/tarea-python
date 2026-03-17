# Día 2: 30 días de programación en Python

# a) Iterar de 0 a 10
print("=== a) De 0 a 10 ===")
for i in range(11):
    print(i, end=" ")
print()

# b) Iterar de 10 a 0
print("=== b) De 10 a 0 ===")
for i in range(10, -1, -1):
    print(i, end=" ")
print()

# c) Triángulo de #
print("=== c) Triángulo ===")
for i in range(1, 8):
    print('#' * i)

# d) Cuadrícula 8x8
print("=== d) Cuadrícula 8x8 ===")
for i in range(8):
    for j in range(8):
        print('#', end=" ")
    print()

# e) Tabla de cuadrados
print("=== e) Cuadrados ===")
for i in range(11):
    print(f"{i} x {i} = {i*i}")

# f) Iterar lista de frameworks
print("=== f) Lista frameworks ===")
for item in ['Python', 'Numpy', 'Pandas', 'Django', 'Flask']:
    print(item)

# g) Números pares de 0 a 100
print("=== g) Números pares ===")
for i in range(0, 101, 2):
    print(i, end=" ")
print()

# h) Números impares de 0 a 100
print("=== h) Números impares ===")
for i in range(1, 101, 2):
    print(i, end=" ")
print()