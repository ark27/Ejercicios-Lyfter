#1. Cree una función que reciba un texto y un carácter, y retorne cuántas veces aparece ese carácter en el texto
#Ejemplo:
#Entrada:
#"programacion"
#"Ingrese el carácter que desea buscar:"
#"o"
#Salida:
#"Se ha encontrado 2 veces el carácter"

my_string = input("ingrese el texto que desea analizar: ")
my_ch = input("ingrese el caracter que desea contar: ")

def how_many_times (a_string,a_ch):
    counter = 0
    for letter in a_string:
        if letter == a_ch:
            counter += 1
    return counter

value = how_many_times (my_string, my_ch)
print (f"Se ha encontrado {value} veces el caracter")

