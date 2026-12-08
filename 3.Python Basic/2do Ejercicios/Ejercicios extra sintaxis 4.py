print ("--- Tabla de multiplicar personalizada--- ")
number = int(input("ingrese un numero del 1 al 10: "))
for counter in range(1,13):
    result = number * counter
    print(f"{number} x {counter} = {result}")

