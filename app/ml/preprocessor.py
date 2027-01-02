from typing import List, Tuple
import pandas as pd
from geopy.distance import geodesic
from app.models.domain import Destination, UserPreferences


class DataPreprocessor:
    def __init__(self, cost_per_km: float = 0.12, base_flight_fee: float = 60.0):
        self.cost_per_km = cost_per_km
        self.base_flight_fee = base_flight_fee

    def load_destinations(self, csv_path: str) -> List[Destination]:
        destinations: List[Destination] = []
        df = pd.read_csv(csv_path)

        for row in df.itertuples():
            dest = Destination(
                city = row.city,
                country = row.country,
                latitude = float(row.latitude),
                longitude = float(row.longitude),
                daily_cost_eur = float(row.daily_cost_eur),
                beach = float(row.beach),
                culture = float(row.culture),
                nightlife = float(row.nightlife),
                nature = float(row.nature),
                relaxation = float(row.relaxation),
            )
            destinations.append(dest)

        return destinations

    def calculate_distance(self, origin: Tuple[float, float], destination: Tuple[float, float]) -> float:
        distance = geodesic(origin, destination).kilometers
        return round(distance, 1)