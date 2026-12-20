#Cree una función que imprima el número de mayúsculas y el número de minúsculas en un string.
#“I love Nación Sushi” → “There’s 3 upper cases and 13 lower cases”

my_string="Estoy Aprendiendo A Programar"

def upper_lower_counter(a_string):
    upper = 0
    lower = 0
    for letter in a_string:
        if letter.islower():
            lower += 1
        elif letter.isupper():
            upper += 1
    return print(f"there's {lower} lower cases and {upper} upper cases in the text")

upper_lower_counter (my_string)
