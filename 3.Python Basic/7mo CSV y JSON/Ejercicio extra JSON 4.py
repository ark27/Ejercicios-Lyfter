import json

def JSON_reader(path):
    with open(path, "r", encoding="utf-8") as file:
        pokemons_info = json.load(file)

    return pokemons_info


def group_pokemons(pokemon_list):
    group_by_type = {}

    for pokemon in pokemon_list:
        pokemon_type = pokemon["type"].strip().casefold()

        if pokemon_type not in group_by_type:
            group_by_type[pokemon_type] = []

        group_by_type[pokemon_type].append(pokemon)

    return group_by_type


def calculate_averages(pokemons_by_type):
    averages = {}

    for key_type in pokemons_by_type:
        pok_list_values = pokemons_by_type[key_type]
        
        total_level = 0

        for pokemon_record in pok_list_values:
            total_level += pokemon_record["level"]

        averages[key_type] = total_level / len(pok_list_values)

    return averages

def show_averages(average_by_type):
    for display_type in average_by_type:
        average_value = average_by_type[display_type]
        print(f"Tipo: {display_type} → Promedio de nivel: {average_value}")


def main():
    input_path = "Pokemon.JSON"

    try:
        pokemons = JSON_reader(input_path)
        grouped_pokemons = group_pokemons(pokemons)
        level_averages = calculate_averages(grouped_pokemons)

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {input_path}.")
    except json.JSONDecodeError:
        print("Error: el contenido del archivo no es un JSON válido.")
    except KeyError as missing_key:
        print(f"Error: falta el campo {missing_key} en un Pokémon.")
    except OSError as file_error:
        print(f"Error al acceder al archivo: {file_error}")
    else:
        show_averages(level_averages)


if __name__ == "__main__":
    main()