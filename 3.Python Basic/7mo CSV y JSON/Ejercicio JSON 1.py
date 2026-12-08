import json

def JSON_reader(path):

    with open (path, "r", encoding="utf-8") as file:
        pokemons_info = json.load(file)

    return pokemons_info

def ask_pokemon_info ():

    print ("Info del Pokemon a agregar")
    name = input("Nombre: ")
    poktype = input("Type: ")
    level = int(input("Level: "))
    weight_kg = float(input("Kilos: "))
    
    shiny_answer = input("¿Es shiny? True o False: ").strip().lower()
    if shiny_answer not in ["true", "false"]:
        raise ValueError("Para shiny, escribe True o False.")
    
    is_shiny = shiny_answer == "true"

    held_item = input("Nombre del item, o escribe none: ").strip()
    if held_item.lower() == "none":
        held_item = None

    skills = [
        input("escriba skill 1: "),
        input("escriba skill 2: "),
        input("escriba skill 3: "),
        input("escriba skill 4: ")
        ]
    
    stats = {
        "hp": int(input("salud: ")),
        "attack": int(input("ataque: ")),
        "defense": int(input("defensa: ")),
        "sp_attack": int(input("ataque sp: ")),
        "sp_defense": int(input("defensa sp: ")),
        "speed": int(input("velocidad: "))
        }
    
    pokemon = {
        "name": name,
        "type": poktype,
        "level":level,
        "weight_kg": weight_kg,
        "is_shiny":is_shiny,
        "held_item":held_item,
        "skills": skills,
        "stats": stats
        }

    return pokemon

def JSON_writer(path, data):

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def main ():
    input_path = "Pokemon.JSON"

    try:
        pokemons = JSON_reader(input_path)
        pokemon = ask_pokemon_info ()
        pokemons.append(pokemon)
        JSON_writer(input_path, pokemons)

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {input_path}.")
    except json.JSONDecodeError:
        print("Error: el contenido del archivo no es un JSON válido.")
    except ValueError as error:
        print(f"Error en los datos ingresados: {error}")
    except OSError as error:
        print(f"Error al acceder al archivo: {error}")
    else:
        print(f"Se agregó {pokemon['name']} correctamente.")

if __name__ == "__main__":
    main()