import os
import shutil

origen = "C:/Logs"
destinos = {
    ".log_app_1": "C:/Logs/APP1",
    ".log_app_2": "C:/Logs/APP2",
    ".log_app_3": "C:/Logs/APP3",
}

for ext, carpeta in destinos.items():
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

for archivo in os.listdir(origen):
    ruta_archivo = os.path.join(origen, archivo)
    _, extension = os.path.splitext(archivo)

    if extension in destinos:
        shutil.move(ruta_archivo, destinos[extension])

print("Clasificación de logs completada.")
