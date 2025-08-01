
"""
try:
    resultado = 0 / 0
    print(resultado)
except ZeroDivisionError as e:
    print(f"Error: {e}")
except ValueError as e:
    print(f"Error de valor: {e}")
"""

try:
    resultado = 10 / 0
    print(resultado)
except ZeroDivisionError as e:
    print(f"error: {e}")
finally:
    print("Se ha ejecutado el bloque finally")

print("Fin del programa")