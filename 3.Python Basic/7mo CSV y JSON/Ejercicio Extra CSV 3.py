# ------ show video game genres ------ 

import csv


def read_games(file_path):
    collected_games = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        csv_reader = csv.reader(file)
        next(csv_reader, None)

        for csv_row in csv_reader:
            collected_games.append(csv_row)

    return collected_games


def count_genres(games):
    genre_counts = {}

    for game in games:
        genre_name = game[1]

        if genre_name not in genre_counts:
            genre_counts[genre_name] = 1
        else:
            genre_counts[genre_name] += 1

    return genre_counts


def show_genre_counts(counted_genres):
    print("Géneros encontrados:")

    sorted_genres = sorted(counted_genres, key=str.casefold)

    for genre_to_show in sorted_genres:
        print(f"{genre_to_show}: {counted_genres[genre_to_show]}")


def main():
    input_path = "videojuegos.csv"

    try:
        loaded_games = read_games(input_path)
        counted_genres = count_genres(loaded_games)

    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {input_path}.")
    except UnicodeDecodeError:
        print("Error: no se pudo leer el archivo como UTF-8.")
    except csv.Error as csv_error:
        print(f"Error al interpretar el CSV: {csv_error}")
    except IndexError:
        print("Error: una fila no tiene la columna de género.")
    except OSError as file_error:
        print(f"Error al abrir o leer el archivo: {file_error}")
    else:
        show_genre_counts(counted_genres)


if __name__ == "__main__":
    main()