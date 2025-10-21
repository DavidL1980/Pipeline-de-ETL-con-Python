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
            
        archivo_log = config['log_file']
        log_dir = os.path.dirname(archivo_log)
        os.makedirs(log_dir, exist_ok=True)

        # Crear o recuperar logger
        logger = logging.getLogger("ETL_Logger")
        logger.setLevel(logging.INFO)

        # 🔑 Limpiar handlers anteriores para evitar conflictos
        if logger.hasHandlers():
            logger.handlers.clear()

        # Handler de archivo con rotación
        file_handler = RotatingFileHandler(
            archivo_log,
            maxBytes=10 * 1024 * 1024,  # 10 MB
            backupCount=5,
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

log = logger()
log.info("🚀 Iniciando pipeline ETL")

'''
# --- PRUEBA ---
if __name__ == "__main__":
    log = logger()
    log.debug("🔎 DEBUG de prueba (no debería salir porque nivel es INFO)")
    log.info("🚀 Iniciando pipeline ETL")
    log.warning("⚠️ Advertencia de prueba")
    log.error("❌ Error de prueba")

    '''
