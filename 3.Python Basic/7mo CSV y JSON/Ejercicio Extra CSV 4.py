# ------ show video game developers ------

import csv


def read_games(file_path):
    collected_games = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        csv_reader = csv.reader(file)
        next(csv_reader, None)  # Saltar los encabezados

        for csv_row in csv_reader:
            collected_games.append(csv_row)

    return collected_games


def ask_developer():
    developer_input = input("Ingrese el nombre del desarrollador: ").strip()

    if len(developer_input) == 0:
        raise ValueError("Debe ingresar el nombre de un desarrollador.")

    return developer_input


def filter_games_by_developer(game_records, expected_developer):
    filtered_games = []
    search_name = expected_developer.casefold()

    for game in game_records:
        developer_name = game[2].strip().casefold()

        if developer_name == search_name:
            filtered_games.append(game)

    return filtered_games


def show_developer_games(matched_games, requested_developer):
    if len(matched_games) == 0:
        print(f"No se encontraron videojuegos desarrollados por {requested_developer}.")
        return

    print(f"Videojuegos desarrollados por {requested_developer}:")

    for game_to_show in matched_games:
        title = game_to_show[0]
        genre = game_to_show[1]
        rating = game_to_show[3]

        print(f"- {title} (Clasificación: {rating}, Género: {genre})")


def main():
    input_path = "videojuegos.csv"

    try:
        loaded_games = read_games(input_path)
        selected_developer = ask_developer()
        matching_games = filter_games_by_developer(
            loaded_games, selected_developer
        )

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {input_path}.")
    except UnicodeDecodeError:
        print("Error: no se pudo leer el archivo como UTF-8.")
    except csv.Error as csv_error:
        print(f"Error al interpretar el CSV: {csv_error}")
    except ValueError as validation_error:
        print(f"Error: {validation_error}")
    except OSError as file_error:
        print(f"Error al abrir o leer el archivo: {file_error}")
    else:
        show_developer_games(matching_games, selected_developer)


if __name__ == "__main__":
    main()