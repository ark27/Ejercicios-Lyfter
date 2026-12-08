#3. Cree una función que reciba un string y retorne cuántas vocales contiene
#Ejemplo:
#Entrada: "Hola mundo"
#Salida: 4

my_string = input("Escriba la frase a evaluar: ")

def how_many_vowels (a_string):
    counter = 0
    for letter in a_string:
        if letter.lower() in "aeiouáéíóú":
            counter += 1
    return counter

counter = how_many_vowels (my_string)
print (counter)

