print ("---verificacion del 30---")
number1 = int(input("Escriba un numero "))
number2 = int(input("Escriba un numero "))
number3 = int(input("Escriba un numero "))
if number1 == 30 or number2 == 30 or number3 == 30:
    print ("Correcto")
elif (number1 + number2 + number3) == 30:
    print("Correcto")
else:
    print("Incorrecto")