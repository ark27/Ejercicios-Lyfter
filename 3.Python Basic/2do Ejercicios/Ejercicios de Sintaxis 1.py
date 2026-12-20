name = "Daniel"
last_name = "Viquez"
age = 36 #int
house_number1 = 100 #int
house_number2 = 101 #int
height = 1.74 #float
license = True #bool
passport = False #bool
anime_list = ["One Piece", "Naruto", "Dragon Ball", "Attack on Titan"] #list
full_info = [name, last_name, age, house_number1, house_number2, height, license, passport] #list

print(name + " " + last_name) #print(name + last_name) puts name and last name without space
print(str(name) + " " + str(age)) #print(name + age) TypeError: can only concatenate str (not "int") to str
print(str(age) + " " + last_name)
print(anime_list[0]+ " " + anime_list[1])
print(name + " " + anime_list[2]) #print(name + anime_list[2]) missing space
print(height + age) #float + int = float
print(license + passport) # True = 1, False = 0, so True + False = 1
print(license + license) # True + True = 2
print(passport + passport) # False + False = 0
print(full_info[5]+passport) # float + bool (false = 0) = float
print(str(full_info[5])+ " " + str(passport)) # convert float and bool to str to concatenate with space