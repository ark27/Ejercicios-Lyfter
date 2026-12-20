def sumar_valores(lista):
    total_sum = 0
    for value in lista:
            try:
                number = float(value)
            except ValueError:
                number = print(f"Elemento invalido: {value}")
            else:
                total_sum += number
                print (f"{number} sumado correctamente")
    print (f"Total de la suma: {total_sum}")

def main():
    my_list = ["10", "hello", 3.5, 2, "Air", "4.5"]
    print ("resultado: ")
    sumar_valores(my_list)

if __name__ == "__main__":
    main()