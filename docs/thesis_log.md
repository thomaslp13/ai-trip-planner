# Ημερολόγιο Πτυχιακής Εργασίας

**Τίτλος:** Σχεδιασμός και Ανάπτυξη Επεξηγήσιμου Συστήματος Σύστασης Ταξιδιωτικών Προορισμών (AI Travel Planner)  
**Επιβλέπων:** κ. Αλέπης  

---

## Μέρα 1: Αρχικό στήσιμο, GitHub & απόφαση για τα δεδομένα

### Τι έκανα σήμερα
* **Δομή φακέλων & περιβάλλον:** Έστησα το project στο VS Code με εικονικό περιβάλλον (`venv`) και χώρισα τους φακέλους ανά αρμοδιότητα (`data/`, `app/models/`, `app/ml/`, `app/api/`, `app/schemas/`).
* **Αντικειμενοστρεφές μοντέλο:** Έγραψα τις βασικές κλάσεις του συστήματος στο `app/models/domain.py` (`TravelStyle`, `UserPreferences`, `Destination`, `FeatureContribution`, `RecommendationResult`), ώστε να δουλεύω με καθαρά αντικείμενα και όχι με χύμα λίστες ή dictionaries.
* **Git & GitHub:** Έφτιαξα το `.gitignore`, ανέβασα το project στο GitHub repository (στο `main` branch) και είμαι έτοιμος να δουλεύω το κάθε νέο κομμάτι σε δικό του branch.
* **Δεδομένα (Budget & Ratings):**
  * Βρήκα τις πόλεις που με ενδιαφέρουν πρόσθεσα τα ημερήσια κόστη των πόλεων στο `destinations.csv` με βάση τις πιο ρεαλιστικές τιμές (Mid-Range) από το *Budget Your Trip*.
  * Δοκίμασα να φέρω αυτόματα τα ratings (`beach`, `culture`, `nightlife`, `nature`, `relaxation`) από APIs (OpenStreetMap/Overpass, Photon, Wikipedia), αλλά είτε έβγαζαν errors/rate limits είτε επέστρεφαν λάθος τιμές (π.χ. «παραλίες» στη Ρώμη και το Μιλάνο).
  * Αποφάσισα να διαγράψω αυτά τα scripts και να βάλω τα ratings χειροκίνητα (1–10) με σταθερό κριτήριο, ώστε το dataset να είναι καθαρό και ρεαλιστικό.

## Μέρα 2: Υλοποίηση των Domain Models (`app/models/domain.py`)
* Έγραψα τις βασικές κλάσεις του συστήματος:
  * `TravelStyle` (Enum) για τα επίπεδα ταξιδιού (*Budget*, *Mid-Range*, *Luxury*) και τους πολλαπλασιαστές κόστους.
  * `UserPreferences` και `Destination` (`@dataclass`) με μέθοδο `to_feature_vector()` για τη μετατροπή των ratings σε διάνυσμα για το ML μοντέλο, και `adjusted_daily_cost()` στο `Destination`.
  * `FeatureContribution` και `RecommendationResult` (`@dataclass`) για τη δομή των τελικών προτάσεων και των εξηγήσεων SHAP.
* Έλεγξα τη λειτουργία τους με ένα γρήγορο test μέσα σε `if __name__ == "__main__":`.