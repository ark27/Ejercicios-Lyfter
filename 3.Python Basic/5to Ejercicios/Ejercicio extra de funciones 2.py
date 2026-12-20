#2. Cree una función que reciba una lista de palabras y un número n, y retorne una nueva lista con solo las palabras que tengan más de n letras
#Ejemplo:
#Entrada: ["cielo", "sol", "maravilloso", "día"]
#"Ingrese el numero de letras minimas en la palabra: " 4
#Salida: ["cielo", "maravilloso"]

my_list = ["Ryu", "Ike", "Link", "Leon", "Cloud", "Mario", "Kratos", "Sekiro", "Wukong", "Sephiroth"]
limit_n = int(input("Mostrar personas que su nombre tengan al menos cuantas letras: "))

def limit_names (a_list,a_value):
    new_list = []
    for word in a_list:
        if len(word) >= a_value:
            new_list.append(word)
    return new_list

print (limit_names(my_list,limit_n))