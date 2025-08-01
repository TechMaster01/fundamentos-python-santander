

mensaje = input("Ingresa un mensaje: ")
print("Tu mensaje es: " + mensaje)

# Escritura en un archivo
archivo = open("datos.txt", "w")
archivo.write(mensaje)
archivo.close()

# Lectura del archivo
archivo = open("datos.txt", "r")
contenido = archivo.read()
print("Contenido del archivo: " + contenido)
archivo.close()


# Uso de 'with' para manejar archivos
# Apertura y cierre automático de un archivo
with open("datos.txt", "r") as archivo:
    contenido = archivo.read()
    print("Contenido del archivo (con 'with'): " + contenido)