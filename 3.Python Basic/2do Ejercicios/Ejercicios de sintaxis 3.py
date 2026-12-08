import random
print("---El numero secreto---")
number = int(input("Ingrese un numero del 1 al 10 "))
secret_number= random.randint(1,10) 
while number != secret_number:
    number = int(input("No es el numero secreto, elija otro "))
print(f"Correcto, el numero secreto es {secret_number}")