#Cree una función que acepte una lista de números y retorne una lista con los números primos de la misma.
#[1, 4, 6, 7, 13, 9, 67] → [7, 13, 67]
#Tip 1: Investigue la lógica matemática para averiguar si un número es primo, y conviértala a código. No busque el código, eso no ayudaría.
#Tip 2: Aquí hay que hacer varias cosas (recorrer la lista, revisar si cada numero es primo, y agregarlo a otra lista).
# Así que lo mejor es agregar otra función para revisar si el numero es primo o no.

#Los menores que 2 no son primos.
#El 2 sí es primo.
#Cualquier otro número par no es primo.
#Para los restantes, probar unicamente los divisores impares: 3, 5, 7, 9 … hasta la raíz cuadrada que seria el limite.
#si hay algun residuo que sea 0, no es primo.


my_number_list = [50, 78, 7, 24, 90, 45, 29, 3, 16, 66, 11, 13, 54]

def is_prime (number):
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    sqr_num = int(number ** 0.5) # se utliza como limite
    for divisor in range(3,sqr_num+1,2): #avanzo de 2 en 2 para evitar los pares que ya fueron evaluados
        if number % divisor == 0:
            return False
    return True

def prime_list (a_list):
    new_list = []
    for number in a_list:
        if is_prime(number) == True:
            new_list.append(number)
    return new_list

print(prime_list(my_number_list))