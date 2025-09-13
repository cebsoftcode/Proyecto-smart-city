from datetime import datetime, timedelta
import random

# Fechas de inicio y fin
start_date = datetime(2025, 3, 1, 0, 0, 0)
end_date = datetime(2025, 4, 30, 0, 0, 0)

# Diferencia en segundos entre ambas fechas
delta = (end_date - start_date).total_seconds()

for i in range(10):
    # Generar segundos aleatorios y sumarlos a la fecha inicial
    random_seconds = random.uniform(0, delta)
    random_datetime = start_date + timedelta(seconds=random_seconds)

    # Mostrar la fecha aleatoria
    print("Fecha aleatoria:", random_datetime.isoformat())
