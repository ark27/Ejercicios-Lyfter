print("---Descubriendo el numero mayor---")
number = float(input("Escriba el 1 numero "))
biggest = number
for counter in range(2,4):
    number = float(input(f"Escriba el {counter} numero "))
    if number > biggest:
        biggest = number
print (f"el mayor numero de los 3 ingresados es {biggest}")