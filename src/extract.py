import pandas as pd
from logger import logger  #OJO logger, lo que hay despues del from debe ser el nombre del arhcivo sin la extension .py donde esta el código del logger

def extraccion_datos(config):
    log = logger()
    try:
        input_file = config.get("input_file")
        delimiter = config.get("delimiter", ",")
        encoding = config.get("encoding", "utf-8")
        header = 0 if config.get("has_header", True) else None

        if not input_file:
            log.error("❌ La ruta del archivo de entrada no está en config.json")
            raise FileNotFoundError("No se definió input_file en config.json")

        log.info(f"📂 Extrayendo datos desde: {input_file}")

        data = pd.read_csv(input_file, delimiter=delimiter, encoding=encoding, header=header)
        log.info(f"✅ Datos extraídos con forma: {data.shape}")
        return data

    except Exception as e:
        log.error(f"❌ Error en la extracción: {str(e)}")
        raise