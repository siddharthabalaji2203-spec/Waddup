class Student:

    def _init_(self,name,department,year):
        self.name = name
        self.department = department
        self.year = year
    def introduce(self):
        print(f"Hi , I'm {self.name} from {self.department} and I am in {self.year} year.")
