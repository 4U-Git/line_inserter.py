Script de Python para modificar archivos de texto agregando elementos de forma periódica

Este script permite leer un archivo de texto línea por línea y agregar automáticamente una palabra o cadena especificada por el usuario cada cierto número de líneas. Además, guarda el resultado en un archivo nuevo en la ubicación que el usuario indique.

Funcionalidades principales:

Leer un archivo de texto desde una ruta proporcionada por el usuario.
Guardar cada línea en una lista, eliminando espacios y saltos de línea innecesarios.
Insertar una palabra o cadena elegida por el usuario después de un intervalo específico de líneas.
Guardar la lista final en un nuevo archivo, en la carpeta y con el nombre que el usuario indique.
Manejo básico de errores: verifica si el archivo de entrada existe y crea automáticamente la carpeta de salida si no existe.

Uso típico:

Ejecutar el script.
Ingresar la ruta del archivo de texto original.
Indicar la palabra a agregar y el intervalo de líneas.
Seleccionar la carpeta y el nombre del archivo de salida.
El script genera un archivo con la modificación solicitada.

Tecnologías:

Python 3
Módulo pathlib para manejo de rutas y archivos
