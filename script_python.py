from pathlib import Path

# archivo de entrada
archivo = input("Ingrese la ruta del archivo: ")
archivo_usuarios = Path(archivo)

agregar = input("Ingrese la palabra a agregar: ")
intervalo = int(input(f"Ingrese el intervalo a introducir {agregar}: "))

lista = []

if archivo_usuarios.is_file():
    with archivo_usuarios.open('r', encoding='utf-8') as f:
        contador = 0
        for linea in f:
            lista.append(linea.strip())
            contador += 1
            if contador % intervalo == 0:
                lista.append(agregar)
    
    # carpeta de salida
    carpeta_salida = input("Indique la carpeta donde quiere guardar el archivo: ")
    nombre_archivo_salida = input("Indique el nombre del archivo de salida: ")
    
    archivo_salida = Path(carpeta_salida) / nombre_archivo_salida  # combina carpeta + archivo
    
    # Guardar
    archivo_salida.write_text("\n".join(lista), encoding='utf-8')
    
    print(f"Archivo guardado en: {archivo_salida}")
    
else:
    print("Archivo no encontrado")
