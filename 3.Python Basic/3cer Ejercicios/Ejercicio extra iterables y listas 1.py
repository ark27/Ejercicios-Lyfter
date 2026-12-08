list_size = int(input("Escriba el numero de cuantos datos va tener la lista "))
my_list = []

for index in range (0,list_size):
    number = int(input(f"Escriba el valor {index+1} de {list_size}: "))
    my_list.append(number)

look_number = int(input("Escriba en numero que desea buscar en la lista: "))
times = 0

for index, number_list in enumerate(my_list):
    if number_list == look_number:
        times += 1

print(f"el numero {look_number} aparece {times} veces")