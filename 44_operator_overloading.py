class cricket_players:
    def __init__(self, name, age, jersey_number, batting_average):
        self.name = name
        self.age = age
        self.jersey_number = jersey_number
        self.batting_average = batting_average

    def __add__ (self, other):
            combine_average = (self.batting_average + other.batting_average)/2
            return f"combine batting average of {self.name} and {other.name}: {combine_average}"
    
    def __lt__(self, other):
        if self.age < other.age:
              return f"{self.name} is younger than {other.name}"
        else:
              return f"{other.name} is younger than {self.name}"
    
    def __eq__(self,other):
         if self.batting_average == other.batting_average:
              return f"both have same batting average"
         else: 
              return f"both have different batting average"
    
    def __str__(self):
         return f"Name: {self.name}| Age: {self.age}| jersey_number: {self.jersey_number}|Batting_average: {self.batting_average}"
        
p1 = cricket_players("Virat kohli", 37, 18, 35)
p2 = cricket_players("Rohit Sharma", 38, 45, 30)
print(p1+p2)
print(p1>p2)
print(p1 == p2)
print(p1)
