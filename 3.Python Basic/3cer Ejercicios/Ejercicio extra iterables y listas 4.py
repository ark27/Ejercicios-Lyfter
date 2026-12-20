my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 150, 200]
total_sum = 0
for number in my_list:
    total_sum += number
average = total_sum / len(my_list)
new_list = []
for index in range (len(my_list)):
    if my_list [index] > average:
        new_list.append(my_list [index])
print (f"promedio es: {average}")
print (new_list)