import pandas as pd
from logger import logger

def transform_data(data):
    log = logger()
    try:
        log.info("🔄 Iniciando transformación de datos")

        if data.empty:
            log.warning("⚠️ DataFrame vacío, no hay datos que transformar")
            return data

        if "date" in data.columns:
            data["date"] = pd.to_datetime(data["date"], errors="coerce")
            log.info("📅 Columna 'date' convertida a datetime")

        columnas_numericas = ["item_price", "quantity", "transaction_amount"]
        if all(col in data.columns for col in columnas_numericas):
            data[columnas_numericas] = data[columnas_numericas].apply(pd.to_numeric, errors="coerce")
            log.info("🔢 Columnas numéricas convertidas")
        else:
            log.warning("⚠️ Faltan columnas numéricas en el DataFrame")

        if data.isnull().values.any():
            nulos = data.isnull().sum().sum()
            log.warning(f"⚠️ El DataFrame contiene {nulos} valores nulos, eliminando filas")
            data = data.dropna()

        data = data.drop_duplicates()
        log.info("✅ Transformación completada")
        return data

    except Exception as e:
        log.error(f"❌ Error en la transformación: {str(e)}")
        raise










"""
import pandas as pd
from log import logger

log = logger()

def transform_data(data):
    try:
        log.info('Inciciando transofrmación de datos')
        log.info("Columnas recibidas: %s", data.columns.tolist())

    # Verifica si el dataframe está vacío
        if data.empty:
            log.warning("El DataFrame está vacío. No hay datos para transformar.")
            return data
        
        #limina duplicados
        num_filas = len(data)
        if 'date' in data.columns:
            data['date'] = pd.to_datetime(data['date'], errors='coerce')
            log.info("Columna 'date' convertida a datetime")
        else:
            log.warning("La columna 'date' no existe en el DataFrame o tiene otro formato. Revisar el dataframe.")

        columnas_numericas = ['item_price', 'quantity', 'transaction_amount']
        if all(col in data.columns for col in columnas_numericas):
            data[columnas_numericas] = data[columnas_numericas].apply(pd.to_numeric, errors='coerce')
            log.info("Columnas numéricas convertidas a tipo numérico")
        else:
            log.warning("Algunas columnas numéricas no existen en el DataFrame o tienen otro formato. Revisar el dataframe.")

        # Manejar vaores nulos
        if data.isnull().values.any():
            num_nulos = data.isnull().sum().sum()
            log.warning("El DataFrame contiene %d valores nulos. Se eliminarán las filas con valores nulos.", num_nulos)
            data = data.dropna()
            log.info("Filas con valores nulos eliminadas.")

        log.info("Número de filas antes de eliminar duplicados: %d", num_filas)
        log.info("Número de filas después de eliminar duplicados: %d", len(data))
        log.info("Número de filas eliminadas: %d", num_filas - len(data))
        log.info("Transformación de datos completada")
        return data
    except Exception as e:
        log.error("Error durante la transformación de datos: %s", str(e))
        raise
"""
        
        