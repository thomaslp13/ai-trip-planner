from dataclasses import dataclass, field
from enum import Enum
from typing import List


class TravelStyle(Enum):
    BUDGET = ("budget", 0.75)
    MID_RANGE = ("mid-range", 1)
    LUXURY = ("luxury", 1.50)
    
    def __init__(self, label: str, cost_multiplier: float):
        self.label = label
        self.cost_multiplier = cost_multiplier



@dataclass
class UserPreferences():
    origin_city : str 
    origin_lat : float
    origin_lon : float
    budget_eur : float
    days : int
    travelers : int
    beach : float
    culture : float
    nightlife : float
    nature : float
    relaxation : float
    travel_style : TravelStyle = TravelStyle.MID_RANGE

    def to_feature_vector(self) -> list[float]:
        return [self.beach, self.culture, self.nightlife, self.nature, self.relaxation]

@dataclass
class Destination():
    city: str
    country: str
    latitude: float
    longitude: float
    daily_cost_eur: float
    beach: float
    culture: float
    nightlife: float
    nature: float
    relaxation: float

    def to_feature_vector(self) -> list[float]:
        return [self.beach, self.culture, self.nightlife, self.nature, self.relaxation]

    def adjusted_daily_cost(self, style: TravelStyle) -> float:
        return(self.daily_cost_eur * style.cost_multiplier)

@dataclass
class FeatureContribution():
    feature_name: str
    contribution_percentage: float
    impact_direction: str

@dataclass
class RecommendationResult():
    destination: Destination
    match_score: float
    estimated_total_cost: float
    distance_km: float
    explanations: List[FeatureContribution] = field(default_factory=list)

if __name__ == "__main__":
    dest = Destination("Athens", "Greece", 37.9838, 23.7275, 154, 8, 10, 8, 6, 6)
    print(dest.adjusted_daily_cost(TravelStyle.MID_RANGE))
    print(dest.to_feature_vector())