print ("---Tiempo de 10min---")
seconds = int(input("Ingrese su tiempo en segundos: "))
if seconds < 600:
    result = 600 - seconds
    print (f"faltan {result} segundos para llegar a 10 minutos")
else:
    if seconds == 600:
        print ("Justo llegaste a 10 minutos")
    else:
        print ("ya te pasaste de 10 minutos")
