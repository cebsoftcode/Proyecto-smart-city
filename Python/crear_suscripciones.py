import requests
import json

ORION_URL = "http://localhost:1026/v2/subscriptions"
HEADERS = {
    "Content-Type": "application/json",
    "Fiware-Service": "smartcity",
    "Fiware-ServicePath": "/",
}

suscripciones = [
    {
        "description": f"Suscripción a Sensor001 para QuantumLeap",
        "subject": {"entities": [{"id": "Sensor001", "type": "Sensor"}]},
        "notification": {
            "attrs": ["temperature", "humidity", "TimeInstant"],
            "metadata": ["dateCreated", "dateModified"],
            "http": {"url": "http://quantumleap:8668/v2/notify"},
        },
        "throttling": 1,
    },
    {
        "description": f"Suscripción a Sensor002 para QuantumLeap",
        "subject": {"entities": [{"id": "Sensor002", "type": "Sensor"}]},
        "notification": {
            "attrs": ["co2", "TimeInstant"],
            "metadata": ["dateCreated", "dateModified"],
            "http": {"url": "http://quantumleap:8668/v2/notify"},
        },
        "throttling": 1,
    },
    {
        "description": f"Suscripción a Sensor003 para QuantumLeap",
        "subject": {"entities": [{"id": "Sensor003", "type": "Sensor"}]},
        "notification": {
            "attrs": ["ph", "temperature", "cloro", "TimeInstant"],
            "metadata": ["dateModified"],
            "http": {"url": "http://quantumleap:8668/v2/notify"},
        },
        "throttling": 1,
    },
]

for suscripcion in suscripciones:
    entidad = suscripcion["subject"]["entities"][0]["id"]
    response = requests.post(ORION_URL, headers=HEADERS, data=json.dumps(suscripcion))

    if response.status_code in (201, 204):
        print(f"✅ Suscripción creada correctamente para {entidad}")
    else:
        print(
            f"❌ Error creando la suscripción para {entidad}: {response.status_code} - {response.text}"
        )
