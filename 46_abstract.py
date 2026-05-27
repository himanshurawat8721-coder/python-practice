from abc import ABC, abstractmethod
class vehicle(ABC):
   
    @abstractmethod
    def horn(self):
        pass

class bike(vehicle):
    def horn(self):
        print("Bike: Beep! Beep!")
    
class car(vehicle):
    def horn(self):
        print("Car: Pon! Pon!")

class truck(vehicle):
    def horn(self):
        print("Truck: Dhaan! Dhaan!")

b1 = bike()
b1.horn()
c1 = car()
c1.horn()
t1 = truck()
t1.horn()