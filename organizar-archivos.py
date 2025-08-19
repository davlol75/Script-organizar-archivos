import os
import shutil


extensiones = {
    "texto" : [".txt", ".docx", ".pdf", ".doc", ".one", ".csv", ".log", ".xml", ".md", ".rtf"],
    "comprimidos" : [".zip", ".rar",".7z"],
    "imagenes" : [".jpg", ".png", ".gif", ".jpeg",".webp"],
    "tablas" : [".xlsx"],
    "videos" : [".mp4", ".mkv", ".mov", ".avi", ".wmv"],
    "audio" : [".mp3", ".wav", ".wma", ".aac", ".ogg", ".flac", ".m4a"]
}

list_dir = os.listdir()

for file in list_dir:
    
    #ignorar las subcarpetas
    if os.path.isdir(file):
        continue

    # Recorremos dinamicamente el diccionario
    for carpeta, exts in extensiones.items():
        # si el archivo termina en alguna extension del a lista
        if any(file.endswith(ext) for ext in exts):
            os.makedirs(carpeta, exist_ok=True) #crear una carpeta si no existe
            shutil.move(file, carpeta) # mover archivo
            break # ya se movio, no seguir buscando