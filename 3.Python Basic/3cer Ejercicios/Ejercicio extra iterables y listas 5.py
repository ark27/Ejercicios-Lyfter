my_list = []
for index in range (5):
    word = str(input(f"Escriba la palabra {index+1}: "))
    my_list.append(word)
print(my_list)
new_list = []
for list_word in my_list:
    word_number = len(list_word)
    if word_number > 4:
        new_list.append (list_word)
print(new_list)