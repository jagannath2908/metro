import random
from datetime import datetime
from backend.utils.config import RIDERSHIP_MODEL


# Simulated Namma Metro ridership model
def get_ridership(from_station: str, to_station: str):
    base = {
        ("Majestic", "MG Road"): 85000,
        ("Majestic", "Indiranagar"): 70000,
        ("Silk Institute", "Majestic"): 60000,
        ("Yelachenahalli", "Majestic"): 45000,
        ("Nagasandra", "Majestic"): 50000,
        ("KR Puram", "Whitefield"): 80000
    }

    key = (from_station, to_station)
    rev = (to_station, from_station)

    if key in base:
        ridership = base[key]
    elif rev in base:
        ridership = base[rev]
    else:
        ridership = random.randint(15000, 85000)

    ridership += random.randint(-3000, 3000)

    return {
        "ridership": max(ridership, 0),
        "timestamp": datetime.utcnow().isoformat(),
        "history": [
            ridership - 5000,
            ridership - 2000,
            ridership,
            ridership + 1500
        ]
    }
