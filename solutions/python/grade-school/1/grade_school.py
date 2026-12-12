"""Given student's name along with the grade they are in, create a roaster
for the school"""

class School:
    """Create the school class"""
    def __init__(self):
        self.student = {}
        self.added_list = []

    def add_student(self, name, grade):
        """
        Adding the student and its grade
        """
        for students in self.student.values():
            if name in students:
                self.added_list.append(False)
                return

        if grade not in self.student:
            self.student[grade] = [name]
        else:
            self.student[grade].append(name)
        self.added_list.append(True)
        

    def roster(self):
        """Add the sorted student"""
        sorted_student = []
        for grade in sorted(self.student):
            sorted_student.extend(sorted(self.student[grade]))
        return sorted_student

    def grade(self, grade_number):
        """
        Given the grade, return the sorted student
        """
        return sorted(self.student.get(grade_number,[]))

    def added(self):
        """Return True if student is not duplicate"""
        return self.added_list
