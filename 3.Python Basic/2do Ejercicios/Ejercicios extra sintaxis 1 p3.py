print ("---Numeros triangulares")
number = int(input("Ingrese un numero entero "))
stored = 0
for counter in range(1, number + 1):
    stored = stored + counter 
print (f"El numero triangular para {number} es {stored}")