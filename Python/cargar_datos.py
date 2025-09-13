import requests
from datetime import datetime, timedelta
import random
import time

ORION_URL = "http://localhost:1026/v2/entities"
HEADERS = {
    "Content-Type": "application/json",
    "Fiware-Service": "smartcity",
    "Fiware-ServicePath": "/",
}

entidades = {
    "Sensor001": ["temperature", "humidity"],
    "Sensor002": ["co2"],
    "Sensor003": ["ph", "temperature", "cloro"],
}

# Fechas de inicio y fin
start_date = datetime(2025, 3, 1, 0, 0, 0)
end_date = datetime(2025, 4, 30, 0, 0, 0)

# Diferencia en segundos entre ambas fechas
delta = (end_date - start_date).total_seconds()


def generar_valor(atributo):
    if atributo == "temperature":
        return round(random.uniform(18, 28), 2)
    elif atributo == "humidity":
        return round(random.uniform(30, 70), 2)
    elif atributo == "co2":
        return round(random.uniform(400, 1000), 2)
    elif atributo == "ph":
        return round(random.uniform(5, 9), 2)
    elif atributo == "cloro":
        return round(random.uniform(0, 3), 2)


# Número de datos por entidad
NUM_DATOS = 400

for entidad_id, atributos in entidades.items():
    print(f"Enviando datos para {entidad_id}")
    for i in range(NUM_DATOS):
        random_seconds = random.uniform(0, delta)
        random_datetime = start_date + timedelta(seconds=random_seconds)

        timestamp = random_datetime.isoformat() + "Z"

        body = {
            "TimeInstant": {"type": "DateTime", "value": timestamp}
        }

        for atributo in atributos:
            body[atributo] = {"type": "Number", "value": generar_valor(atributo)}

        time.sleep(0.5)
        url = f"{ORION_URL}/{entidad_id}/attrs"
        res = requests.post(url, headers=HEADERS, json=body)

        print(f"Enviando dato {i + 1}/{NUM_DATOS} para {entidad_id} a {timestamp}")
        if res.status_code not in (204, 200):
            print(f"Error al enviar dato: {res.status_code} - {res.text}")
