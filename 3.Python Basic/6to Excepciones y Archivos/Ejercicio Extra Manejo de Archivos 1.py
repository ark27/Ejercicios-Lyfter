def read_file(path):
    reading = []
    
    with open (path, "r", encoding="utf-8") as file:
        reading = file.readlines()

    return reading

def remove_jump_lines(text_list):
    
    for index, line in enumerate(text_list):
            text_list[index] = line.rstrip("\n")
    
    return text_list

def one_sentence(a_clean_text):
    one_line = ""
    for line in a_clean_text:
        one_line += line + " "

    return one_line.rstrip(" ")

def write_file(path, text):
    with open (path, "w", encoding="utf-8") as file:
        file.write(text)

def main():
    input_path = "C:/Users/ark_d/Desktop/Daniel/Lyfter/3.Python Basic/6to Excepciones y Archivos/La Batalla del Valle.txt"
    output_path = "C:/Users/ark_d/Desktop/Daniel/Lyfter/3.Python Basic/6to Excepciones y Archivos/La Batalla del Valle una linea.txt"

    try:
        file_to_read = read_file(input_path)
        file_to_clean = remove_jump_lines(file_to_read)
        final_text = one_sentence(file_to_clean)
        write_file(output_path, final_text)

    except ValueError:
        print("algo salio mal")
    
    except FileNotFoundError:
        print("Error: no se encontró el archivo o alguna carpeta de la ruta.")    
    else:
        print("Se creó el archivo nuevo correctamente.")

if __name__ == "__main__":
    main()