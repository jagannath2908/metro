from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.services.geo import get_station_location
from backend.services.ridership_api import get_ridership
from backend.services.graphs import create_ridership_graph
from backend.models.schemas import RidershipResponse


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/ridership", response_model=RidershipResponse)
def ridership(from_station: str, to_station: str):
    data = get_ridership(from_station, to_station)

    from_loc = get_station_location(from_station)
    to_loc = get_station_location(to_station)

    graph_url = create_ridership_graph(data["history"])

    return {
        "from_station": from_station,
        "to_station": to_station,
        "ridership": data["ridership"],
        "timestamp": data["timestamp"],
        "graph_url": graph_url,
        "from_location": from_loc,
        "to_location": to_loc
    }
