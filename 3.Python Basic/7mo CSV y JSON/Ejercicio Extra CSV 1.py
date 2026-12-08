#------ CSV reader -------- 

import csv


def read_games(file_path):
    collected_games = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        csv_reader = csv.reader(file)
        next(csv_reader, None)

        for csv_row in csv_reader:
            collected_games.append(csv_row)

    return collected_games


def show_game(row):
    title = row[0]
    genre = row[1]
    developer = row[2]
    rating = row[3]

    print(f"Nombre: {title}")
    print(f"Género: {genre}")
    print(f"Desarrollador: {developer}")
    print(f"Clasificación: {rating}")
    print()


def main():
    input_path = "videojuegos.csv"

    try:
        games = read_games(input_path)
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {input_path}.")
    except UnicodeDecodeError:
        print("Error: no se pudo leer el archivo como UTF-8.")
    except csv.Error as csv_error:
        print(f"Error al interpretar el CSV: {csv_error}")
    except OSError as file_error:
        print(f"Error al abrir o leer el archivo: {file_error}")
    else:
        for game_in_row in games:
            show_game(game_in_row)


if __name__ == "__main__":
    main()