def read_songs(path_lista_canciones):
    songs = []
    
    with open(path_lista_canciones, "r", encoding="utf-8") as file:
        songs = file.readlines()

    return songs


def ordered_songs(songs):
    songs.sort()
    return songs


def write_songs(path_new_file, songs):
    with open(path_new_file, "w", encoding="utf-8") as file:
        for song in songs:
            file.write(song)

def main():
    try:
        songs = read_songs("C:/Users/ark_d/Desktop/Daniel/Lyfter/3.Python Basic/6to Excepciones y Archivos/canciones.txt")
        ordered_list = ordered_songs(songs)
        write_songs("C:/Users/ark_d/Desktop/Daniel/Lyfter/3.Python Basic/6to Excepciones y Archivos/canciones_ordenadas.txt", ordered_list)

    except FileNotFoundError:
        print("Error: no se encontró el archivo canciones.txt.")

    except PermissionError:
        print("Error: no tienes permiso para leer o escribir los archivos.")

    else:
        print("Se creó el archivo canciones ordenadas.txt correctamente.")

if __name__ == "__main__":
    main()