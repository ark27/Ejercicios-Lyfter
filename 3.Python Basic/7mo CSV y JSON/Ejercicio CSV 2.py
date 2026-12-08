import csv


def ask_num_games():
    while True:
        try:
            count = int(input("¿Cuántos videojuegos desea ingresar? "))

            if count < 1:
                raise ValueError

        except ValueError:
            print("Ingrese un número entero mayor que cero.")
        else:
            return count


def ask_game():
    game = {
        "nombre": input("Nombre: "),
        "genero": input("Género: "),
        "desarrollador": input("Desarrollador: "),
        "clasificacion": input("Clasificación ESRB (por ejemplo, E, T o M): "),
    }

    return game


def save_games(file_path, data):
    headers = ["nombre", "genero", "desarrollador", "clasificacion"]

    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers, dialect="excel-tab")
        writer.writeheader()
        writer.writerows(data)


def main():
    count = ask_num_games()
    games = []

    for index in range(count):
        print(f"\nVideojuego {index + 1} de {count}")
        game = ask_game()
        games.append(game)

    try:
        save_games("videojuegos.csv", games)
    except PermissionError:
        print("Error: no se pudo escribir en el archivo. Si está abierto en Excel, ciérrelo e inténtelo de nuevo.")
    except OSError as error:
        print(f"Error al guardar el archivo: {error}")
    else:
        print("\nSe guardaron los videojuegos en videojuegos.csv.")


if __name__ == "__main__":
    main()