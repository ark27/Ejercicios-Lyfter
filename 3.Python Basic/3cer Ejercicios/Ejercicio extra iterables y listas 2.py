my_list = [2, 3, 7, 10, -1, -2, 6, 8]
counter = 0
for number in range (0, len(my_list)):
    negative = my_list[number]
    if negative <= 0:
        counter +=1
if counter == 0:
    print(f"Lista correcta, solo hay numeros positivos")
else:
    print(f"Lista incorrecta, hay {counter} numeros negativos o iguales a 0")