from typing import List, Tuple
import pandas as pd
from sklearn.neighbors import NearestNeighbors
from app.models.domain import Destination, UserPreferences, RecommendationResult

class RecommenderEngine:
    def __init__(self, metric: str = "cosine"):
        self.metric = metric

    def recommend(self, eligible_destinations: List[Tuple[Destination, float, float]], preferences: UserPreferences, top_k: int = 5) -> List[RecommendationResult]:
        if not eligible_destinations:
            return []