#Realizado por: Juan Antonio Domínguez Juárez
#Este es un comentario de una línea

#Este es un comentario
#Que ocupa varias lineas

"""Este es otro ejemplo 
de comentario multilínea """

'''Este es otro ejemplo 
de comentario multilínea'''

entero = 50 #Números enteros
decimal = 3.1416 #Números decimales (float)
logico = True #Boolean
nombre = "Juan" #String

print(type(entero))
print(type(decimal))
print(type(logico))
print(type(nombre))

#Declara variables que almacene su nombre, apellido paterno, apellido materno, edad, estatura


nombre = "Braulio"
apellido_m ="Caamal"
apellido_p = "Can" 
edad = 20
estatura = 1.70

print(nombre)
print(apellido_p)
print(apellido_m)
print(edad)
print(estatura)

#list, tuple, set, dict, arrays, range, frozenset, nontype, complex

#Str - inmutable
nombreMateria = "Programacion"
print(nombreMateria[2])
print(nombreMateria[-1])
print(nombreMateria[0:6])

#list - mutable
calificaciones = [8.5, 9.0, 7.5, 10.0]
calificaciones.append(9.5)
calificaciones[0] = 8.0
print(calificaciones)

#tuple - inmutable
coordenadas = (19.4326, -99.1332)
print(coordenadas[0])

# dict - clave:valor
alumno = {'nombre': 'Mario', 'edad': 28, 'promedio': 9.4}
print(alumno['nombre'])
alumno['promedio'] = 9.6
print (alumno)

#Crea un diccionario con TUS datos: nombre, edad y materia favorita. Imprime solo tu nombre accediendo a la clave correcta.


diccionario = {"nombre": "alexandro", "edad": 17, "materia favorita": "structured programming"}
print(diccionario["nombre"])