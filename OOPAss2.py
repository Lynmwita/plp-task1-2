# Base class
class Vehicle:
    def move(self):
        """Method to be overridden by child class"""
        return "Vehicle is moving"
    
# Child class 1
class Car(Vehicle):
    def move(self):
        return "Driving "
    
# Child class 2
class Plane(Vehicle):
    def move(self):
        return "Flying "
    
# Child class 3
class Boat(Vehicle):
    def move(self):
        return "Sailing "
    
# Child class 4
class Bike(Vehicle):
    def move(self):
        return "Riding "
    
# Example usage
vehicles = [Car(), Plane(), Boat(), Bike()]  # corrected list name

for v in vehicles:
    print(v.move())

