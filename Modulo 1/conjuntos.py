frutas = {"manzana", "banana", "naranja"}
numeros = set([1, 2, 3, 4, 5])

conjunto1 = {1, 2, 3, 4, 5}
conjunto2 = {4, 5, 6, 7, 8}
union = conjunto1.union(conjunto2)  # Unión de conjuntos
interseccion = conjunto1.intersection(conjunto2)  # Intersección de conjuntos
diferencia1a2 = conjunto1.difference(conjunto2)  # Diferencia de conjunto1 respecto a conjunto2
diferencia2a1 = conjunto2.difference(conjunto1)  # Diferencia de conjunto2 respecto a conjunto1
diferencia_simetrica = conjunto1.symmetric_difference(conjunto2)  # Diferencia simétrica

# print("union ",union)  # Imprime la unión de los conjuntos
# print("interseccion ",interseccion)  # Imprime la intersección de los conjuntos
# print("diferencia 1 a 2 ",diferencia1a2)  # Imprime la diferencia de conjunto1 respecto a conjunto2
# print("diferencia 2 a 1 ",diferencia2a1)  # Imprime la diferencia de conjunto2 respecto a conjunto1
print("diferencia simetrica ",diferencia_simetrica)  # Imprime la diferencia simétrica de los conjuntos


# print(frutas)  # Imprime el conjunto de frutas
# print(numeros)  # Imprime el conjunto de números