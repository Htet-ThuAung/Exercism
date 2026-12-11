"""Determining which plants each child is the kindergarten class
is responsible for."""
class Garden:
    """Class representing which student need to plant which plant."""
    
    PLANTS = {
        "G": "Grass",
        "C": "Clover",
        "R": "Radishes",
        "V": "Violets"
    }
    
    """inintalizing the class"""
    def __init__(self, diagram, students=None):
        
        self.diagram = diagram
        self.students = students
        
        if self.students is None:
            self.students = [
                "Alice",
                "Bob",
                "Charlie",
                "David",
                "Eve",
                "Fred",
                "Ginny",
                "Harriet",
                "Ileana",
                "Joseph",
                "Kincaid",
                "Larry"
            ]
        else:
            self.students = sorted(students)

    
    def plants(self, student):
        """Plants that will each child get
        Parameters:
            student(str): the student name
        Returns:
            plants(list): list of the plant the child is responsible for
        """
        
        index = self.students.index(student)
        start = index * 2
        row_1 , row_2 = self.diagram.split("\n")
        two_letter_row_1 = row_1[start: start+2]
        two_letter_row_2 = row_2[start: start+2]
        four_letter = two_letter_row_1 + two_letter_row_2

        return [self.PLANTS[letter] for letter in four_letter]