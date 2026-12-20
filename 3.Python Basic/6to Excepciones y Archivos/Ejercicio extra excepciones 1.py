def ask_for_name():  
    the_name = input("Ingrese su nombre: ")
    if the_name.isdigit():
        raise ValueError("El nombre no puede ser un numero")
    
    return the_name

def ask_for_age():
    try:    
        the_age = int(input("Ingrese su edad en numero: "))
    except ValueError:
        raise ValueError("Debe ser un numero")
    if the_age < 0:
        raise ValueError("Esa edad no existe")
    if the_age > 130:
        raise ValueError("Es muy probable que nadie tiene esa edad")
    return the_age

def main():
    try:
        name = ask_for_name()
        age = ask_for_age()
    except ValueError as ve:
        print(f"algo salio mal: {ve}")
    else:    
        print (f"Hola {name}, su edad es {age}")

if __name__ == "__main__":
    main()