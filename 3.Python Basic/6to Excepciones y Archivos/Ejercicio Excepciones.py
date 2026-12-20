#Cree una calculadora por linea de comando. Esta debe de tener un número actual, y un menú para decidir qué operación hacer con otro número:
#1. Suma
#2. Resta
#3. Multiplicación
#4. División
#5. Borrar resultado
#   Al seleccionar una opción, el usuario debe ingresar el nuevo número a sumar, restar, multiplicar, o dividir por el actual. El resultado debe pasar a ser el nuevo numero actual.
#   Debe de mostrar mensajes de error si el usuario selecciona una opción invalida, o si ingresa un número invalido a la hora de hacer la operación.


def menu(present_number):
        print(f"\nNumero actual: {present_number}")
        print("""1. Suma
2. Resta
3. Multiplicación
4. División
5. Reset
0. Salir""")

def selection():
    try:
        option = int(input("Seleccione una opción: "))
    except ValueError:
        raise ValueError("Error: debe ingresar un número entero para elegir una opción.")

    if option < 0 or option > 5:
        raise ValueError("la opcion seleccionada no existe")

    return option
        
def calculate(option, current):    
    try:
        new_number = float(input("Ingrese el valor para la operacion: "))
    except ValueError:
        raise ValueError("Debe ingresar un numero valido")
        
    if option == 1:
            current += new_number
    elif option == 2:
            current -= new_number
    elif option == 3:
            current *= new_number
    elif option == 4:
            current /= new_number
    return current

def calculator ():
    current_number = 1
    while True:
        menu(current_number)
        try:
            option = selection()

            if option == 0:
                print ("Termino la calculadora")
                break
            
            elif option == 5:
                current_number = 1
                print ("Reset de Calculadora")
                continue

            current_number = calculate (option, current_number)
            print(f"El resultado es: {current_number}")
        
        except ValueError as ve:
            print(f"Error: {ve}")
        except ZeroDivisionError as zde:
            print(f"Error: no se puede dividir entre 0 {zde}")
        
if __name__ == "__main__":
    calculator()
