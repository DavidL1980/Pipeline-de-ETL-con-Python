from logger import logger
import pandas as pd

def carga_data(transformed_data, config):
    log = logger()
    try:
        output_file = config.get("output_file")
        if not output_file:
            log.error("❌ No se definió output_file en config.json")
            raise FileNotFoundError("No se definió output_file en config.json")

        log.info(f"💾 Guardando datos en: {output_file}")

        if output_file.endswith(".xlsx"):
            transformed_data.to_excel(output_file, index=False)
        else:
            transformed_data.to_csv(output_file, index=False)

        log.info("✅ Datos cargados correctamente")

    except Exception as e:
        log.error(f"❌ Error en la carga: {str(e)}")
        raise







""""
from log import logger
import pandas as pd
import json
from pathlib import Path 

log = logger()

def carga_data(transformed_data):
    try:
        root_load = Path(__file__).parent.parent.resolve() / "Config" / "config.json"
        with open(root_load, "r", encoding="utf-8") as file:
            config = json.load(file)

        root_load = config['output_file']
        log.info(f'Cargando datos en:{root_load}')

        transformed_data.to_csv(root_load, index=False)
        log.info('Datos cargados correctamente.')
    except Exception as e:
        log.error(f'Error al cargar los datos: {e}')
        raise
        

"""