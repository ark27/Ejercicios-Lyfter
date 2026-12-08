my_list = [ 3, 5, 8, 10, -2, 0, -5, -10, 100, 90, -6]
minor = my_list[0]
for index, number in enumerate(my_list):
    if minor > number:
        minor = number
print(f"el menor valor en la lista es: {minor}")
