from typing import List, Tuple
import pandas as pd
from geopy.distance import geodesic
from app.models.domain import Destination, UserPreferences
import csv

class DataPreprocessor():
    def __init__(self, cost_per_km: float = 0.12, base_flight_fee: float = 60.0):
        self.cost_per_km = cost_per_km
        self.base_flight_fee = base_flight_fee

    def load_destinations(csv_path : str) -> list[Destination]:
        destinations: List[Destination] = []
        with open("destinations.csv", encoding= 'utf-8-sig') as csvfile:
            csvreader = csv.DictReader(csvfile)

            count = 0

            for row in csvreader:
                count = count + 1
                if count > 51:
                    break
                Destination.append(row['city'])
