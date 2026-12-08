countries = {'Costa Rica': 'San Jose', 'Mexico': 'Cuidad de Mexico', 'USA': 'Washintgton DC', 'Canada': 'Ottawa', 'Colombia': 'Bogota', 'Argentina': 'Buenos Aires'}
only_english_c = ["USA", "Canada"]

for key in only_english_c:
        if key in countries:
            countries.pop(key)

print(countries)