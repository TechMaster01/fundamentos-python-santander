# error de sintaxis
def mi_funcion() # Falta los dos puntos
    print("Hola")

# error de variables no definidas
print(variable_no_definida)

# error de tipado
resultado = 5 + "10"

# error de índice fuera de rango
# Este error ocurre cuando intentas acceder a un índice que no existe en una lista
# Por ejemplo, si tienes una lista con 3 elementos y tratas de acceder al índice
# 3, obtendrás un error de índice fuera de rango.
lista = [1, 2, 3]
print(lista[3])  # El índice 3 está fuera del rango