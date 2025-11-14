from pydantic import BaseModel

class RidershipResponse(BaseModel):
    from_station: str
    to_station: str
    ridership: int
    timestamp: str
    graph_url: str
    from_location: dict
    to_location: dict
