import logging
import os
import json
from logging.handlers import RotatingFileHandler
from pathlib import Path

def logger():
    try:
        # Ruta al archivo de configuración
        root_log = Path(__file__).parent.parent / "Config" / "config.json"
        with open(root_log, "r", encoding="utf-8") as file:
            config = json.load(file)
            # hasta acá estoy abriendo el archivo json y cargando su contenido en la variable config
            
        archivo_log = config['log_file'] # extraigo la ruta del archivo de log del config.json
        log_dir = os.path.dirname(archivo_log) # extraer la ruta donde se va a guardar el archivo de log. o sea la carpeta donde se va a guardar el archivo de log
        os.makedirs(log_dir, exist_ok=True) # crear la carpeta si no existe. exist_ok=True: evita error si la carpeta ya existe

        # Crear o recuperar logger
        logger = logging.getLogger("ETL_Logger") #crea el objeto logger con el nombre ETL_Logger, con el objetivo de registrar mensajes de log, gestiona los mensajes que
        logger.setLevel(logging.INFO) # configura el mínimo de severidad

        # 🔑 Limpiar handlers anteriores para evitar conflictos
        if logger.hasHandlers():
            logger.handlers.clear()

        # esta línea configura como se va a manejar el archivo de log
        file_handler = RotatingFileHandler(
            archivo_log,  # ruta del archivo de log
            maxBytes=10 * 1024 * 1024,  # tamaño del archivo de log en bytes (10 MB), cuando lega a este tamaño, crea un nuevo archivo
            backupCount=5,  # cantidad de archivo a almacenar como respaldo, cuando llega a 5 archivos, borra el más viejo
            encoding="utf-8"            # ⚡ importante para emojis o tildes
        )
        file_handler.setLevel(logging.INFO)

        # Handler de consola
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # Formato común
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        # Agregar handlers al logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        return logger

    except Exception as e:
        print(f"❌ Error configurando logger: {str(e)}")
        raise







# el siguiente código es como estaba anterior



"""

# __file__: es una variable especial en Python que contiene la ruta del archivo actual, o sea la ruta donde esta este código
# .resolve: convierte esa ruta en una ruta absoluta.
# parent: accede al directorio padre del archivo actual. con otro parent accede a la carpeta anterior y si me quiero devolver mas pongo otro parent


import logging
import os
import json
from logging.handlers import RotatingFileHandle
from pathlib import Path  # Path: modulo para facilitar el manejo de rutas de archivos y directorios
from typing import Optional


def logger():
    try:
        # Leer config.json
        root_log = Path(__file__).parent.parent / "Config" / "config.json"
        with open(root_log, "r", encoding="utf-8") as file:
            config = json.load(file)
            # hasta acá estoy abriendo el archivo json y cargando su contenido en la variable config

        archivo_log = config['log_file']  # extrae la ruta del archivo de log del config.json
        log_dir = os.path.dirname(archivo_log) # extrae la ruta donde se va a guardar el archivo de log. o sea la carpeta donde se va a guardar el archivo de log
        os.makedirs(log_dir, exist_ok=True) # crea la carpeta si no existe. exist_ok=True: evita error si la carpeta ya existe

        # luego de estar parado dentro de la carpeta donde se alamaccenará el log, se Configura el logger
        logger = logging.getLogger("ETL_Logger")  # crea el objeto loger con el nombre ETL_Logger, con el objetivo de registrar mensajes de log, gestiona los mensajes que 
        # se escribiran en log_ejer2.txt
        logger.setLevel(logging.INFO)   # configura el minimo de severidad, solo los mensajes de nivel INFO y superiores (WARNING, ERROR, CRITICAL) se registrarán.
        # o sea, filtra los mensajes de log para que solo se guarden los importantes
        # estos mensajes: WARNING, ERROR, CRITICA, son predefinidos en el modulo logging de python, o sea, los mensajes cuando se llame a "logger"

        # Evitar duplicar handlers si ya existen
        if not logger.handlers:  # para verificar si ya existen handlers (manejadores) asociados al logger
            # manejadores: son objetos que determinana dón de y cómo se envían o almacenan los mensajes de log
            file_handler = logging.FileHandler(archivo_log)  # crea un manejador que escribe mensajes de log en un archivo, este:archivo_log
            console_handler = logging.StreamHandler() # crea un manejador que envia mensajes de log a la consola

            formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")  # para definir el formato de los mensajes de log
            file_handler.setFormatter(formatter) # aplica el formato definido en formatter al manejador de archivo
            console_handler.setFormatter(formatter) # aplica el formato definido en formatter al manejador de consola

            logger.addHandler(file_handler)  # asocia el manejador de archivo al logger, o sea, los mensajes se van a guardar en el archivo
            logger.addHandler(console_handler)

        return logger

    except Exception as e:
        print(f"❌ Error configurando logger: {str(e)}")
        raise


"""


