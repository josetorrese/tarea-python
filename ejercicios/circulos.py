import math

# a) Área del círculo con radio = 30
radio = 30
area_of_circle = math.pi * radio ** 2
print(f"Área del círculo (r=30): {area_of_circle:.2f} m²")

# b) Circunferencia del círculo con radio = 30
circum_of_circle = 2 * math.pi * radio
print(f"Circunferencia del círculo (r=30): {circum_of_circle:.2f} m")

# c) Radio como entrada del usuario
radio_usuario = float(input("Ingrese el radio del círculo: "))
area_usuario = math.pi * radio_usuario ** 2
print(f"Área del círculo con radio {radio_usuario}: {area_usuario:.2f}")