"""Given a person's allergy score, determine whether or not
they're allergic to a given item"""
class Allergies:
    """Initializing the allergies class"""
    def __init__(self, score):
        self.score = score

        self.allergens = {
            "eggs": 1,
            "peanuts": 2,
            "shellfish": 4,
            "strawberries" : 8,
            "tomatoes": 16,
            "chocolate": 32,
            "pollen": 64,
            "cats": 128
        }

    def allergic_to(self, item):
        """Return allergic or not to a item"""
        return bool(self.score & self.allergens[item])

    @property
    def lst(self):
        """Return the list of allergies items"""
        allergies_items = []
        for item in self.allergens:
            if self.allergic_to(item):
                allergies_items.append(item)
        return allergies_items
