📂 Organizador de Archivos en Python

Este script organiza automáticamente los archivos de una carpeta en subcarpetas según su extensión (documentos, imágenes, música, archivos comprimidos, etc.).

Es ideal para mantener ordenada tu carpeta de Descargas o cualquier otra con muchos archivos mezclados.

🚀 Características

Detecta extensiones comunes (.txt, .pdf, .jpg, .png, .mp3, .zip, .rar...).

Crea las carpetas automáticamente si no existen.

Mueve los archivos a su carpeta correspondiente.

Fácil de personalizar: solo edita el diccionario extensiones para agregar más tipos de archivos.

🛠️ Requisitos

Python 3.x

Librerías estándar (os, shutil) → no necesitas instalar nada extra.

📌 Uso

Descarga o clona este repositorio:

git clone https://github.com/TU-USUARIO/organizador-archivos.git
cd organizador-archivos


Coloca el script en la carpeta que quieras organizar, o ajusta la ruta en el código para apuntar a otra carpeta.

Ejecuta el script:

python organizador.py


¡Listo! Los archivos se moverán a subcarpetas como texto, imagenes, comprimidos, etc.

📷 Ejemplo

Antes:

/Descargas
   - tarea.docx
   - foto.png
   - musica.mp3
   - archivo.zip


Después de ejecutar el script:

/Descargas
   /texto
      - tarea.docx
   /imagenes
      - foto.png
   /musica
      - musica.mp3
   /comprimidos
      - archivo.zip

🔧 Personalización

Edita el diccionario en el código para agregar más extensiones:

extensiones = {
    "texto" : [".txt", ".docx", ".pdf", ".doc", ".one", ".csv", ".log", ".xml", ".md", ".rtf"],
    "comprimidos" : [".zip", ".rar",".7z"],
    "imagenes" : [".jpg", ".png", ".gif", ".jpeg",".webp"],
    "tablas" : [".xlsx"],
    "videos" : [".mp4", ".mkv", ".mov", ".avi", ".wmv"],
    "audio" : [".mp3", ".wav", ".wma", ".aac", ".ogg", ".flac", ".m4a"]
}

Autor: Cristian Londono(davlol75)