class Computer:

    def __init__(self, brand, logo):

        self.brand = brand
        self.logo = logo

    def reveal(self):

        print(f"This is a computer of the brand {self.brand} and has the logo of a {self.logo}")
