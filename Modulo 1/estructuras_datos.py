frutas = ["manzana", "banana", "cereza", "datil"]

autos = ['Mazda', 'Toyota', 'Ford', 'Chevrolet', 'Honda']

frutas.insert(2, "pera")

print(frutas)
frutas.reverse()
print(frutas)



frutas.append("kiwi")
autos.append("Nissan")


frutas.remove("banana")
frutas.remove("datil")

numeros = [1, 2, 3, 4, 5]
cuadrados = [x ** 2 for x in numeros if x % 2 != 0]
print(cuadrados)  # Imprime [4, 16]