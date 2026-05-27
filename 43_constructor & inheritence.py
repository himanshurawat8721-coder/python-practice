class cricket_players:
    country = "India"
    def __init__(self, name, age, jersey_number, batting_average):
        self.name = name
        self.age = age
        self.jersey_number = jersey_number
        self.batting_average = batting_average
        
        
        
    def get_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"jersey_number: {self.jersey_number}")
        print(f"batting_average: {self.batting_average}")
        print(f"country: {self.country}")
        
p1= cricket_players("Virat kohli", 37, 18, 40.00)
p1.get_info()
p2= cricket_players("Rohit Sharma", 39, 45, 35.00)

p2.get_info()


class all_rounders(cricket_players):  #this is how inhertence works
    def __init__ (self, name, age, jersey_number, batting_average):
        super().__init__(name, age, jersey_number, batting_average)
    def get_info(self):
        super().get_info()
        print(f"Best all rounder in the world")
        # print(f"Name: {self.name}")
        # print(f"Age: {self.age}")
        # print(f"jersey_number: {self.jersey_number}")
        # print(f"batting_average: {self.batting_average}")
        # print(f"country: {self.country}3

a1 = all_rounders("Ravindra Jadeja", 32, 25, 55)
a1.get_info()