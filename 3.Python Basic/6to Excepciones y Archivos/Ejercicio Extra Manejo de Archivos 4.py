def ask_text():

    line_text = input("Escriba una linea de texto: ")
    return line_text

def write_file(path, line):
    with open (path, "a", encoding="utf-8") as file:
        file.write(line + "\n")

def main():
    output_path = "C:/Users/ark_d/Desktop/Daniel/Lyfter/3.Python Basic/6to Excepciones y Archivos/Texto de la ultima linea.txt"

    try:
        new_line = ask_text()
        write_file(output_path, new_line)

    except ValueError:
        print("algo salio mal")
    
    except FileNotFoundError:
        print("Error: no se encontró el archivo o alguna carpeta de la ruta.")    
    
    else:
        print("Se agrego la ultima linea correctamente.")

if __name__ == "__main__":
    main()