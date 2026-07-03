class Student:

    def __init__(self, name, department, year):

        self.name = name
        self.department = department
        self.year = year

    def introduce(self):

        print(f"Hi, I'm {self.name} from {self.department}, Year {self.year}.")
