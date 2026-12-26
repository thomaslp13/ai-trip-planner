from typing import List, Tuple
import pandas as pd
from geopy.distance import geodesic
from app.models.domain import Destination, UserPreferences

class DataPreprocessor():
    def __init__(self, cost_per_km: float = 0.12, base_flight_fee: float = 60.0):
        self.cost_per_km = cost_per_km
        self.base_flight_fee = base_flight_fee