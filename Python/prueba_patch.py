import requests
import json

url = "http://localhost:1026/v2/entities/Room001/attrs"
headers = {
    "Content-Type": "application/json",
    # "Fiware-Service": "smartcity",
    # "Fiware-ServicePath": "/"
}

data = {
    "temperature": {
        "value": 30,
        "type": "Number"
    }
}

response = requests.patch(url, headers=headers, data=json.dumps(data))

# Mostrar información de la respuesta
print("Status Code:", response.status_code)
print("Response Headers:", response.headers)
print("Response Text:", response.text)