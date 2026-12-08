my_list = [3,5,7,8,10,11,90,93,27,12,34,33,56,67,66,88,54,23,24,27,100,99,200,17]

for index in range(len(my_list)-1,-1,-1):
    number = my_list[index]%2
    if number != 0:
        my_list.pop(index)
print (my_list)