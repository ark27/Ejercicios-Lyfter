def read_text(path):
    file_text = ""
    
    with open(path, "r", encoding="utf-8") as file:
        file_text = file.read()

    return file_text

def split_elements (text):
    elements_text = text.split()

    return elements_text

def total_elements (a_list):
    total_len = len(a_list)
    return total_len

def main ():
    input_path = "C:/Users/ark_d/Desktop/Daniel/Lyfter/3.Python Basic/6to Excepciones y Archivos/La Batalla del Valle.txt"

    try:
        text_list = split_elements(read_text(input_path))
        length = total_elements(text_list)

    except ValueError:
        print("Error: algo salio mal")
    
    except FileNotFoundError:
        print("Error: no se encontró el archivo o alguna carpeta de la ruta.")    
    
    else:
        print(f"Este archivo tiene {length} palabras")

if __name__ == "__main__":
    main()