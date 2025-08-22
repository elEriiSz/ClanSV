import os
import json
from datetime import timedelta

def importar_json(ruta_archivo):
    try:
        # Abrir el archivo JSON y cargar su contenido
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo)
        return datos
    except FileNotFoundError:
        print("El archivo no se encontró. Verifica la ruta.")
    except json.JSONDecodeError:
        print("Error al decodificar el archivo JSON. Asegúrate de que esté bien formado.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")


def segundos_a_hhmmss(segundos):
    # Crear un objeto timedelta a partir de los segundos
    tiempo = timedelta(seconds=segundos)
    # Formatear el tiempo en hh:mm:ss
    return str(tiempo)

ruta_archivo = '/usr/share/MinecraftSV/ClanSV/usercache.json'  # Cambia esto por la ruta de tu archivo JSON
datos_json = importar_json(ruta_archivo)

for i in range(0, len(datos_json)):
    try:
        with open("/usr/share/MinecraftSV/ClanSV/world/stats/"+datos_json[i].get("uuid")+".json", 'r', encoding='utf-8') as stats:
            json_stats = json.load(stats)
            print(datos_json[i].get("name") + " -- " + datos_json[i].get("uuid") + " ->   " + segundos_a_hhmmss((json_stats["stats"].get("minecraft:custom").get("minecraft:play_time")/20)))
    except FileNotFoundError:
        print("Ocurrio un error al leer")

            
