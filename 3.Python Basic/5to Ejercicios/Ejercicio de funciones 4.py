#Cree una función que le dé la vuelta a un string y lo retorne.
#Esto ya lo hicimos en iterables.
#“Hola mundo” → “odnum aloH”

my_string = "Waiting for Zelda OOT"


def reverse_text(a_string):
    reverse_string = ""
    for index in range (len(a_string)-1,-1,-1):
        reverse_string = reverse_string + a_string[index]
    return reverse_string

print(reverse_text(my_string))
