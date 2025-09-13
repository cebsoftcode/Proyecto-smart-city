import pandas as pd
from sqlalchemy import create_engine
from crate import client as crate_client  # para evitar conflicto con pymongo.MongoClient
from datetime import datetime
from pymongo import MongoClient
import math
import json

# --- 1. Conexión a MongoDB ---
mongo_uri = "mongodb://localhost:27017/"
mongo_client = MongoClient(mongo_uri)

db = mongo_client["smartCityDB"]
coleccion = db["medias_sensores"]

# --- 2. Conexión a CrateDB ---
# Usamos crate_client para no confundir con MongoClient
crate_connection = crate_client.connect("http://localhost:4200/", username="crate")
crate_cursor = crate_connection.cursor()

# --- 3. Query para extraer datos agregados ---
query = """
    SELECT
        entity_id,
        date_trunc('day', timeinstant) AS day,
        AVG(temperature) AS avg_temp,
        MAX(temperature) AS max_temp,
        MIN(temperature) AS min_temp,
        AVG(humidity) AS avg_hum,
        MAX(humidity) AS max_hum,
        MIN(humidity) AS min_hum,
        AVG(co2) AS avg_co2,
        MAX(co2) AS max_co2,
        MIN(co2) AS min_co2,
        AVG(cloro) AS avg_cloro,
        MAX(cloro) AS max_cloro,
        MIN(cloro) AS min_cloro,
        AVG(ph) AS avg_ph,
        MAX(ph) AS max_ph,
        MIN(ph) AS min_ph
    FROM mtsmartcity.etsensor
    GROUP BY entity_id, day
    ORDER BY entity_id, day
"""

crate_cursor.execute(query)
columns = [desc[0] for desc in crate_cursor.description]
data = crate_cursor.fetchall()

# --- 4. Convertir a DataFrame ---
df = pd.DataFrame(data, columns=columns)

# --- 5. Guardar en MongoDB ---
# Convertimos cada fila del dataframe a dict y lo insertamos en MongoDB
for _, row in df.iterrows():
    # Convertir numpy types a python nativos para evitar errores en MongoDB
    doc = {col: (row[col].item() if hasattr(row[col], 'item') else row[col]) for col in df.columns}
    coleccion.insert_one(doc)
    
# --- 6. Guardamos en .json para utilizarlo en Power BI ---

# Obtiene todos los documentos
documentos = list(coleccion.find())

# Limpieza para exportar correctamente a JSON
def limpiar_documento(doc):
    doc["_id"] = str(doc["_id"])  # Convierte ObjectId a string
    for k, v in doc.items():
        if isinstance(v, float) and math.isnan(v):  # Reemplaza NaN por null
            doc[k] = None
    return doc

documentos_limpios = [limpiar_documento(doc) for doc in documentos]

# Exporta a archivo JSON
with open("exportado.json", "w", encoding="utf-8") as f:
    json.dump(documentos_limpios, f, indent=2, ensure_ascii=False)
