my_list = []
major = 0
for index in range (0,10):
    number = int(input(f"Escriba el valor {index+1} de 10: "))
    my_list.append(number)
    if number > major:
        major = number
print (f"Las lista de numeros es {my_list}. El mas alto es {major}")

