#!/usr/bin/env python3

# Definir variables con todos los caracteres
import string

letras_minusculas = string.ascii_lowercase  # a-z
letras_mayusculas = string.ascii_uppercase  # A-Z
numeros = string.digits  # 0-9
simbolos = "!@#$%^&*()_-+=[]{}|;:,.<>?/"  # Símbolos comunes
todos_caracteres = letras_minusculas + letras_mayusculas + numeros + simbolos

# Palabras base relacionadas con UAB
palabras_base = ["uab", "pc", "admin", "colegio", "universidad", "estudiante", "profesor", "lab", "computadora", "facultad", "ingenieria"]

# Años comunes
anios = ["2025", "2024", "2023", "2022", "2021", "123", "456", "789", "2020"]

# Crear archivo de diccionario
with open('/tmp/custom_dict.txt', 'w') as f:
    # 1. Combinaciones: palabra_base + año + símbolo
    for palabra in palabras_base:
        for anio in anios:
            for simbolo in simbolos:
                f.write(f"{palabra}{anio}{simbolo}\n")  # ej: uab2025!
                f.write(f"{palabra.capitalize()}{anio}{simbolo}\n")  # ej: Uab2025!
    
    # 2. Combinaciones: palabra_base + símbolo + año
    for palabra in palabras_base:
        for simbolo in simbolos:
            for anio in anios:
                f.write(f"{palabra}{simbolo}{anio}\n")  # ej: uab!2025
    
    # 3. Solo palabras base en diferentes capitalizaciones
    for palabra in palabras_base:
        f.write(f"{palabra}\n")
        f.write(f"{palabra.upper()}\n")  # ej: UAB
        f.write(f"{palabra.capitalize()}\n")  # ej: Uab
    
    # 4. Contraseñas comunes globales
    comunes = ["password", "123456", "admin123", "qwerty", "welcome", "password123", "adminadmin", "root", "toor"]
    for pwd in comunes:
        f.write(f"{pwd}\n")
        f.write(f"{pwd.upper()}\n")
        for simbolo in simbolos:
            f.write(f"{pwd}{simbolo}\n")  # ej: password!
    
    # 5. Generar algunas combinaciones aleatorias de 6-8 caracteres (opcional)
    import random
    for _ in range(10000):  # 10,000 combinaciones aleatorias
        longitud = random.randint(6, 8)
        contrasena = ''.join(random.choice(todos_caracteres) for _ in range(longitud))
        f.write(f"{contrasena}\n")

print("Diccionario personalizado creado en: /tmp/custom_dict.txt")
print("Total de líneas generadas:")  # Podemos añadir un contador