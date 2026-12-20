from dataclasses import dataclass, field
from enum import Enum
from typing import List


class TravelStyle(Enum):
    """Επίπεδο ταξιδιού βάσει της μεθοδολογίας Budget Your Trip."""
    BUDGET = ("budget", 0.60)
    MID_RANGE = ("mid_range", 1.00)
    LUXURY = ("luxury", 1.75)

    def __init__(self, label: str, cost_multiplier: float):
        self.label = label
        self.cost_multiplier = cost_multiplier


@dataclass
class UserPreferences:
    """Αναπαριστά το προφίλ και τις προτιμήσεις του χρήστη."""
    origin_city: str
    origin_lat: float
    origin_lon: float
    budget_eur: float
    days: int
    travelers: int
    beach: float          # Κλίμακα 0 - 10
    culture: float        # Κλίμακα 0 - 10
    nightlife: float      # Κλίμακα 0 - 10
    nature: float         # Κλίμακα 0 - 10
    relaxation: float     # Κλίμακα 0 - 10
    travel_style: TravelStyle = TravelStyle.MID_RANGE

    def to_feature_vector(self) -> List[float]:
        """Επιστρέφει τις θεματικές προτιμήσεις ως διάνυσμα για το ML μοντέλο."""
        return [
            self.beach,
            self.culture,
            self.nightlife,
            self.nature,
            self.relaxation,
        ]


@dataclass
class Destination:
    """Αναπαριστά έναν ταξιδιωτικό προορισμό (οντότητα του συστήματος)."""
    city: str
    country: str
    latitude: float
    longitude: float
    daily_cost_eur: float  # Βασικό κόστος Mid-Range ανά άτομο / ημέρα
    beach: float
    culture: float
    nightlife: float
    nature: float
    relaxation: float

    def to_feature_vector(self) -> List[float]:
        return [
            self.beach,
            self.culture,
            self.nightlife,
            self.nature,
            self.relaxation,
        ]

    def adjusted_daily_cost(self, style: TravelStyle) -> float:
        """Υπολογίζει το ημερήσιο κόστος προσαρμοσμένο στο travel style."""
        return self.daily_cost_eur * style.cost_multiplier


@dataclass
class FeatureContribution:
    """Αναπαριστά τη συνεισφορά ενός χαρακτηριστικού στην τελική πρόταση (XAI)."""
    feature_name: str
    contribution_percentage: float
    impact_direction: str  # "positive" ή "negative"


@dataclass
class RecommendationResult:
    """Αναπαριστά το τελικό αποτέλεσμα σύστασης για έναν προορισμό."""
    destination: Destination
    match_score: float
    estimated_total_cost: float
    distance_km: float
    explanations: List[FeatureContribution] = field(default_factory=list)