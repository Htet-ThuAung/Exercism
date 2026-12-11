"""Highest score component of a classic Frogger game"""
class HighScores:
    """Creating highest score class"""
    def __init__(self, scores):
        self.scores = scores

    def personal_best(self):
        """Returns the highest score"""
        return max(self.scores)

    def latest(self):
        """Returns the last added score"""
        return self.scores[-1]

    def personal_top_three(self):
        """Last three highest score"""
        sorted_score = sorted(self.scores, reverse=True)
        return sorted_score[:3]