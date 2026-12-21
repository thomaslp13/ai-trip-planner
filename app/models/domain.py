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



print(TravelStyle.LUXURY.cost_multiplier)