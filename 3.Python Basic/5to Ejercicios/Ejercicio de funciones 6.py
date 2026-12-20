#Cree una función que acepte un string con palabras separadas por un guion y retorne un string igual pero ordenado alfabéticamente.
#Hay que convertirlo a lista, ordenarlo, y convertirlo nuevamente a string.
#“python-variable-funcion-computadora-monitor” → “computadora-funcion-monitor-python-variable”


my_string = "Link-Sekiro-Wukong-Kratos-Mario-Cloud-Gerald-Leon"

def string_to_list (string1):
    my_list = []
    aux_string = ""
    for letter in string1:
        if letter != "-":
            aux_string += letter
        elif letter == "-":
            my_list.append(aux_string)
            aux_string = ""
    my_list.append(aux_string)
    return my_list

def a_to_z_to_string (a_list):
    a_list.sort()
    return "-".join(a_list)
    #ordered_string = ""
    #for word2 in range (len(a_list)):
        #if word2 != len(a_list)-1:
            #ordered_string += a_list[word2]+"-"
        #elif word2 == len(a_list)-1:
            #ordered_string += a_list[word2]
    #return ordered_string
    
first_list = string_to_list(my_string)
print(a_to_z_to_string (first_list))
