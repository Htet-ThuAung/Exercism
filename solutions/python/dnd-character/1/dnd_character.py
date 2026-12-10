"""Dugeons & Dragon (D&D) game, a random character generator following 6 rules.
"""
from random import randint
class Character:
    """
    Characteristic of the chracter
    """
    def __init__(self):        
        self.strength = self.ability()
        self.dexterity = self.ability()
        self.constitution = self.ability()
        self.intelligence = self.ability()
        self.wisdom = self.ability()
        self.charisma = self.ability()

        self.hitpoints = 10 + modifier(self.constitution)

    
    @staticmethod
    def ability():
        """
        The ability of the character
        """
        rolls = [randint(1, 6) for _ in range(4)]
        rolls.remove(min(rolls))
        ability_score = sum(rolls)
        return ability_score

def modifier(value):
    """
    this function modifies the character
    """
    return (value - 10)//2

