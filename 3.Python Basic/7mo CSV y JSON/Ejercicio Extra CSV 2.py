#------ classification game shower -------- 
import csv


def read_games(file_path):
    collected_games = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        csv_reader = csv.reader(file)
        next(csv_reader, None)

        for csv_row in csv_reader:
            collected_games.append(csv_row)

    return collected_games


def ask_rating():
    valid_ratings = ["E", "T", "M", "AO", "RP"]
    rating_options = ", ".join(valid_ratings)

    entered_rating = input(f"Ingrese una clasificación ESRB ({rating_options}): ").strip().upper()

    if entered_rating not in valid_ratings:
        raise ValueError(f"Clasificación inválida. Opciones: {rating_options}.")

    return entered_rating


def filter_games(game_records, expected_rating):
    filtered_games = []

    for game in game_records:
        game_rating = game[3].strip().upper()

        if game_rating == expected_rating:
            filtered_games.append(game)

    return filtered_games


def show_game(game_data):
    title = game_data[0]
    genre = game_data[1]
    developer = game_data[2]
    rating = game_data[3]

    print(f"Nombre: {title}")
    print(f"Género: {genre}")
    print(f"Desarrollador: {developer}")
    print(f"Clasificación: {rating}")
    print()


def main():
    input_path = "videojuegos.csv"

    try:
        loaded_games = read_games(input_path)
        entered_rating = ask_rating()
        matching_games = filter_games(loaded_games, entered_rating)
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {input_path}.")
    except UnicodeDecodeError:
        print("Error: no se pudo leer el archivo como UTF-8.")
    except csv.Error as csv_error:
        print(f"Error al interpretar el CSV: {csv_error}")
    except IndexError:
        print("Error: una fila no tiene la columna de clasificación.")
    except ValueError as input_error:
        print(input_error)
    except OSError as file_error:
        print(f"Error al abrir o leer el archivo: {file_error}")
    else:
        if len(matching_games) == 0: 
            print(f"No se encontraron videojuegos con clasificación {entered_rating}.")
        else:
            for game_in_row in matching_games:
                show_game(game_in_row)


if __name__ == "__main__":
    main()
