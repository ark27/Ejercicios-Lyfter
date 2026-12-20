import json

def JSON_reader(path):

    with open (path, "r", encoding="utf-8") as file:
        pokemons_info = json.load(file)

    return pokemons_info

def main ():
    input_path = "Pokemon.JSON"

    try:
        pokemons = JSON_reader(input_path)
        counter = 1
        for pokemon in pokemons:
            print (f"El pokemon {counter}: ")
            print (f"Nombre: {pokemon['name']}")
            print (f"Ataque: {pokemon['stats']['attack']}")
            print (f"Defensa: {pokemon['stats']['defense']}")
            print (f"Velocidad: {pokemon['stats']['speed']}\n")
            counter += 1

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {input_path}.")
    except json.JSONDecodeError:
        print("Error: el contenido del archivo no es un JSON valido.")
    except OSError as error:
        print(f"Error al acceder al archivo: {error}")

if __name__ == "__main__":
    main()