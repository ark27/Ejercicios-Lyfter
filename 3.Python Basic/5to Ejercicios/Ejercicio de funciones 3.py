#Cree una función que retorne la suma de todos los números de una lista.
#La función va a tener un parámetro (la lista) y retornar un número (la suma de todos sus elementos).
#[4, 6, 2, 29] → 41

list1 = [1,2,3,5,7,11]

def sum_list_values (a_list):
    total = 0
    for number in a_list:
        total+=number
    return total


print (f"La sumatoria de la lista es {sum_list_values(list1)}")