import json

def JSON_reader(path):

    with open (path, "r", encoding="utf-8") as file:
        pokemons_info = json.load(file)

    return pokemons_info

def ask_pokemon_type ():
    poktype = input("ingrese tipo de pokemon (Fuego, Hierba, Fantasma, Electrico): ").strip()
    return poktype

def pokemon_searcher (pokemon_list, pokemon_type):

    type_list = []
    for pokemon in pokemon_list:
        if pokemon_type.casefold() == pokemon['type'].casefold():
            type_list.append(pokemon['name'])
    return type_list

def main ():
    input_path = "Pokemon.JSON"

    try:
        pokemons = JSON_reader(input_path)
        poktype = ask_pokemon_type()
        type_list = pokemon_searcher(pokemons,poktype)

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {input_path}.")
    except json.JSONDecodeError:
        print("Error: el contenido del archivo no es un JSON válido.")
    except ValueError as error:
        print(f"Error en los datos ingresados: {error}")
    except OSError as error:
        print(f"Error al acceder al archivo: {error}")
    else:
        if type_list == []:
            print("No hay pokemones de ese tipo.")
        else:
            print("Los pokemon que existen de ese tipo son: ")
            for name in type_list:
                print (name)

if __name__ == "__main__":
    main()