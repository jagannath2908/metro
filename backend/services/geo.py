import requests
from backend.utils.config import GEO_API_KEY, GEO_URL



def get_station_location(station_name: str):
    params = {
        "text": f"Namma Metro {station_name}, Bangalore",
        "apiKey": GEO_API_KEY
    }

    response = requests.get(GEO_URL, params=params)
    response.raise_for_status()

    data = response.json()

    # Geoapify returns data inside: features -> geometry -> coordinates
    if data.get("features"):
        coords = data["features"][0]["geometry"]["coordinates"]
        return {
            "lon": coords[0],
            "lat": coords[1]
        }

    return {
        "lat": None,
        "lon": None
    }
