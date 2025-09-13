import requests

ORION_URL = "http://localhost:1026/v2/entities"
HEADERS = {
    "Content-Type": "application/json",
    "Fiware-Service": "smartcity",
    "Fiware-ServicePath": "/"
}

entidades = [
    {
        "id": "Sensor001",
        "type": "Sensor",
        "temperature": {
            "value": 0,
            "type": "Number"
        },
        "humidity": {
            "value": 0,
            "type": "Number"
        },
        "TimeInstant": {
            "type": "DateTime",
            "value": "2025-03-01T00:00:00Z"
        }
    },
    {
        "id": "Sensor002",
        "type": "Sensor",
        "co2": {
            "value": 0,
            "type": "Number"
        },
        "TimeInstant": {
            "type": "DateTime",
            "value": "2025-03-01T00:00:00Z"
        }
    },
    {
        "id": "Sensor003",
        "type": "Sensor",
        "ph": {
            "value": 0,
            "type": "Number"
        },"temperature": {
            "value": 0,
            "type": "Number"
        },"cloro": {
            "value": 0,
            "type": "Number"
        },
        "TimeInstant": {
            "type": "DateTime",
            "value": "2025-03-01T00:00:00Z"
        }
    }
]

for entidad in entidades:
    response = requests.post(ORION_URL, headers=HEADERS, json=entidad)
    if response.status_code == 201:
        print(f"✅ Entidad {entidad['id']} creada")
    elif response.status_code == 422:
        print(f"⚠️  Entidad {entidad['id']} ya existe")
    else:
        print(f"❌ Error al crear {entidad['id']}: {response.status_code} - {response.text}")
