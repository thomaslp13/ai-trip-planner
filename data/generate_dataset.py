import os
import pandas as pd


def create_european_cities_dataset():

    cities_data = [
        # city, country, lat, lon, daily_cost_eur (Mid-Range), beach, culture, nightlife, nature, relaxation
        ("Athens", "Greece", 37.9838, 23.7275, 135, 8, 10, 8, 6, 6),
        ("Thessaloniki", "Greece", 40.6401, 22.9444, 115, 6, 8, 9, 6, 6),
        ("Chania", "Greece", 35.5138, 24.0180, 140, 10, 7, 6, 9, 9),
        ("Rome", "Italy", 41.9028, 12.4964, 215, 4, 10, 7, 5, 5),
        ("Milan", "Italy", 45.4642, 9.1900, 230, 1, 8, 8, 4, 4),
        ("Naples", "Italy", 40.8518, 14.2681, 165, 7, 9, 7, 7, 6),
        ("Palermo", "Italy", 38.1157, 13.3615, 150, 9, 8, 6, 8, 8),
        ("Barcelona", "Spain", 41.3851, 2.1734, 210, 8, 9, 10, 6, 6),
        ("Madrid", "Spain", 40.4168, -3.7038, 195, 1, 9, 9, 5, 5),
        ("Seville", "Spain", 37.3891, -5.9845, 165, 2, 9, 8, 6, 7),
        ("Valencia", "Spain", 39.4699, -0.3763, 170, 8, 8, 7, 7, 8),
        ("Malaga", "Spain", 36.7213, -4.4214, 165, 9, 7, 7, 7, 8),
        ("Lisbon", "Portugal", 38.7223, -9.1393, 185, 8, 9, 8, 7, 7),
        ("Porto", "Portugal", 41.1579, -8.6291, 160, 7, 8, 7, 7, 8),
        ("Faro", "Portugal", 37.0194, -7.9322, 155, 10, 6, 6, 8, 9),
        ("Paris", "France", 48.8566, 2.3522, 265, 1, 10, 8, 5, 5),
        ("Nice", "France", 43.7102, 7.2620, 235, 9, 7, 7, 8, 8),
        ("Lyon", "France", 45.7640, 4.8357, 205, 1, 9, 7, 7, 7),
        ("Berlin", "Germany", 52.5200, 13.4050, 185, 1, 9, 10, 6, 5),
        ("Munich", "Germany", 48.1351, 11.5820, 220, 1, 8, 8, 8, 6),
        ("Hamburg", "Germany", 53.5511, 9.9937, 200, 2, 8, 9, 6, 6),
        ("Amsterdam", "Netherlands", 52.3676, 4.9041, 250, 2, 9, 9, 6, 6),
        ("Rotterdam", "Netherlands", 51.9244, 4.4777, 210, 3, 7, 8, 6, 6),
        ("Brussels", "Belgium", 50.8503, 4.3517, 205, 1, 8, 7, 5, 6),
        ("Bruges", "Belgium", 51.2093, 3.2247, 215, 3, 9, 4, 7, 9),
        ("Vienna", "Austria", 48.2082, 16.3738, 210, 1, 10, 7, 7, 7),
        ("Salzburg", "Austria", 47.8095, 13.0550, 205, 1, 9, 5, 9, 8),
        ("Prague", "Czech Republic", 50.0755, 14.4378, 145, 1, 9, 9, 6, 6),
        ("Budapest", "Hungary", 47.4979, 19.0402, 135, 1, 9, 9, 6, 7),
        ("Warsaw", "Poland", 52.2297, 21.0122, 120, 1, 8, 8, 6, 6),
        ("Krakow", "Poland", 50.0647, 19.9450, 115, 1, 9, 8, 7, 7),
        ("London", "United Kingdom", 51.5072, -0.1276, 275, 1, 10, 9, 5, 4),
        ("Edinburgh", "United Kingdom", 55.9533, -3.1883, 225, 2, 9, 7, 9, 7),
        ("Dublin", "Ireland", 53.3498, -6.2603, 235, 3, 8, 9, 7, 6),
        ("Copenhagen", "Denmark", 55.6761, 12.5683, 260, 4, 8, 8, 7, 7),
        ("Stockholm", "Sweden", 59.3293, 18.0686, 245, 4, 8, 8, 8, 7),
        ("Oslo", "Norway", 59.9139, 10.7522, 270, 3, 7, 6, 10, 8),
        ("Helsinki", "Finland", 60.1699, 24.9384, 235, 3, 7, 6, 9, 8),
        ("Zurich", "Switzerland", 47.3769, 8.5417, 310, 2, 8, 6, 9, 8),
        ("Geneva", "Switzerland", 46.2044, 6.1432, 300, 2, 8, 6, 9, 8),
        ("Dubrovnik", "Croatia", 42.6507, 18.0944, 185, 9, 9, 6, 8, 8),
        ("Split", "Croatia", 43.5081, 16.4402, 165, 9, 8, 7, 8, 8),
        ("Ljubljana", "Slovenia", 46.0569, 14.5058, 155, 1, 8, 6, 9, 8),
        ("Sofia", "Bulgaria", 42.6977, 23.3219, 85, 1, 7, 7, 8, 6),
        ("Bucharest", "Romania", 44.4268, 26.1025, 95, 1, 7, 8, 6, 6),
        ("Belgrade", "Serbia", 44.7866, 20.4489, 95, 1, 7, 9, 6, 6),
        ("Reykjavik", "Iceland", 64.1466, -21.9426, 290, 1, 6, 6, 10, 9),
        ("Valletta", "Malta", 35.8989, 14.5146, 175, 9, 8, 6, 6, 8),
        ("Nicosia", "Cyprus", 35.1856, 33.3823, 140, 7, 7, 6, 6, 7),
        ("Istanbul", "Turkey", 41.0082, 28.9784, 115, 4, 10, 8, 6, 5),
    ]

    columns = [
        "city", "country", "latitude", "longitude",
        "daily_cost_eur", "beach", "culture", "nightlife", "nature", "relaxation"
    ]

    df = pd.DataFrame(cities_data, columns=columns)

    os.makedirs("data/raw", exist_ok=True)
    output_path = "data/raw/destinations.csv"
    df.to_csv(output_path, index=False)
    print(f"Ενημερωμένο dataset αποθηκεύτηκε ({len(df)} πόλεις) στο: {output_path}")


if __name__ == "__main__":
    create_european_cities_dataset()