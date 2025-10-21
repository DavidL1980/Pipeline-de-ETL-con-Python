import json
from pathlib import Path
from logger import logger
from extract import extraccion_datos
from transform import transform_data
from load import carga_data

# OJO: los nombres despues del from deben ser los nombres de los archivos sin la extension .py donde esta el código de cada etapa

def pipeline_etl():
    log = logger()
    log.info("🚀 Iniciando pipeline ETL")

    try:
        # Leer configuración una sola vez
        config_path = Path(__file__).parent.parent / "Config" / "config.json"
        with open(config_path, "r", encoding="utf-8") as file:
            config = json.load(file)

        # 1. Extracción
        data = extraccion_datos(config)

        # 2. Transformación
        transformed = transform_data(data)

        # 3. Carga
        carga_data(transformed, config)

        log.info("🎉 Pipeline ETL finalizado con éxito")

    except Exception as e:
        log.error(f"❌ Error en el pipeline: {str(e)}")
        raise

if __name__ == "__main__":
    pipeline_etl()












"""
import pandas as pd
import json
from pathlib import Path
from log import logger
from extraccion import extraccion_datos
from transformacion import transform_data
from carga import carga_data


def pipeline_etl():
    log = logger()  # llama a setup_logger para registrar eventos
    log.info("Iniciando pipeline ETL para el ejercicio N°2.")
    try:
        # 1. Leer configuración una sola vez
        config_path = Path(__file__).parent.parent / "Config" / "config.json"
        with open(config_path, "r", encoding="utf-8") as file:
            config = json.load(file)

        # 2. Extracción
        data = extraccion_datos(config)
        log.info("Datos extraídos correctamente.")
        
        # 3. Transformación
        transformacion = transform_data(data)
        log.info("Datos transformados correctamente.")
        
        # 4. Carga
        carga = carga_data(transformacion)
        log.info("Datos cargados correctamente.")
        
    except (FileNotFoundError, pd.errors.ParserError, PermissionError) as e: #except Exception as e: de esta manera funciona
        log.error(f"Error en el pipeline: {str(e)}")

if __name__ == "__main__":
    pipeline_etl()


    """