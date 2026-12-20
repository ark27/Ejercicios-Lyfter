def read_file(path):
    file_list = []
    
    with open (path, "r", encoding="utf-8") as file:
        file_list = file.readlines()

    return file_list

def go_upper(a_list):
    b_list = []
    for line in a_list:
        b_list.append(line.upper())
    
    return b_list

def write_file(path, lines):
    with open (path, "w", encoding="utf-8") as file:
        file.writelines(lines)

def main():
    input_path = "C:/Users/ark_d/Desktop/Daniel/Lyfter/3.Python Basic/6to Excepciones y Archivos/La Batalla del Valle.txt"
    output_path = "C:/Users/ark_d/Desktop/Daniel/Lyfter/3.Python Basic/6to Excepciones y Archivos/La Batalla del Valle MAYUS.txt"

    try:
        file_read = read_file(input_path)
        file_upper = go_upper(file_read)
        write_file(output_path, file_upper)

    except ValueError:
        print("algo salio mal")
    
    except FileNotFoundError:
        print("Error: no se encontró el archivo o alguna carpeta de la ruta.")    
    else:
        print("Se creó el archivo nuevo correctamente.")

if __name__ == "__main__":
    main()