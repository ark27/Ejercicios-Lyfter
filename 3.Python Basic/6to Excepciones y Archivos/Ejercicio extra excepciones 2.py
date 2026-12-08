def convertir_a_entero(lista):
    
    for value in lista:
        try:
            number = int(value)
        except ValueError:
            print(f"no se pudo convertir el elemento: {value}")
        else:
            print (f"{value} \"convertido\" a {number}")

def main():
    My_list = ["100", "hello", "3.14", "2", "Air"]
    print ("resultado: ")
    convertir_a_entero(My_list)

if __name__ == "__main__":
    main()