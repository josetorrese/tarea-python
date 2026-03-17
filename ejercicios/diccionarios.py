# a) Diccionario vacío llamado perro
perro = {}

# b) Agregar datos al diccionario perro
perro['nombre'] = 'Max'
perro['color'] = 'Café'
perro['raza'] = 'Labrador'
perro['patas'] = 4
perro['edad'] = 3
print("Diccionario perro:", perro)

# c) Diccionario estudiante
estudiante = {
    'nombre': 'Jose',
    'apellido': 'García',
    'sexo': 'Masculino',
    'edad': 30,
    'estado_civil': 'Soltero',
    'habilidades': ['Python', 'Redes', 'Ciberseguridad'],
    'pais': 'México',
    'ciudad': 'Mérida',
    'direccion': 'Calle Principal #123'
}

# d) Longitud del diccionario
print("Longitud del diccionario estudiante:", len(estudiante))

# e) Tipo de dato de habilidades
habilidades = estudiante['habilidades']
print("Habilidades:", habilidades)
print("Tipo de dato:", type(habilidades))

# f) Agregar habilidades
estudiante['habilidades'].append('Linux')
estudiante['habilidades'].append('Firewall')
print("Habilidades actualizadas:", estudiante['habilidades'])

# g) Claves como lista
claves = list(estudiante.keys())
print("Claves:", claves)

# h) Valores como lista
valores = list(estudiante.values())
print("Valores:", valores)

# i) Lista de tuplas con items()
tuplas = list(estudiante.items())
print("Lista de tuplas:", tuplas)

# j) Eliminar un elemento
del estudiante['estado_civil']
print("Diccionario sin 'estado_civil':", estudiante)

# k) Eliminar el diccionario perro
del perro
print("Diccionario 'perro' eliminado.")