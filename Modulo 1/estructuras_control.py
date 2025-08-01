edad = 18

calificacion = 5


""" if edad >=18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")


if calificacion > 6:
    print("Aprobaste")
elif calificacion == 6:
    print("Apenas pasaste")
else:
    print("Reprobaste") """


if edad >= 18 and calificacion >= 6:
    print("Eres mayor de edad y aprobaste")
elif edad < 18 and calificacion >= 6:
    print("Eres menor de edad y aprobaste")
elif edad >= 18 and calificacion < 6:
    print("Eres mayor de edad y reprobaste")
else:
    print("Eres menor de edad y reprobaste")