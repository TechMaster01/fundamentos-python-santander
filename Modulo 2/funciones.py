def saludar():
    print("¡Hola, mundo!")

def saludame(nombre):
    print(f"¡Hola, {nombre}!")

def suma (a, b):
    return a + b

# print(suma(5, 5))

# saludar()
# saludame("Evenezer")

elevar2potencia = lambda x: x ** 2
elevar3potencia = lambda x: x ** 3

# print("Numero 5 elevado a la 2 potencia ", elevar2potencia(5))
# print("Numero 5 elevado a la 3 potencia ", elevar3potencia(5))

def calcular_media(*numeros):
    if len(numeros) == 0:
        return 0
    return sum(numeros) / len(numeros)

# print(calcular_media(10, 15, 20, 30, 35, 70, -10, 50))

sumar = lambda *numeros: sum(numeros)

print(sumar(10, 20, 30, 40, 50))