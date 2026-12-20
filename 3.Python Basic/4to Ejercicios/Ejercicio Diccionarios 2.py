countries = ["Costa Rica", "Mexico", "USA", "Canada", "Colombia", "Argentina"]
capitals = ["San Jose", "Cuidad de Mexico", "Washington DC", "Ottawa", "Bogota", "Buenos Aires"]

new_dict = {}
counter = 0

while counter < len(countries) and counter < len(capitals):
    new_dict[countries[counter]] = capitals[counter]
    counter += 1

print (new_dict)