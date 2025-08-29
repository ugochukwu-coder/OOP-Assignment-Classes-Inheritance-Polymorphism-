# Assignment 1: Design Your Own Class

# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Derived Class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        # Call parent constructor
        super().__init__(brand, model)
        self.storage = storage
        self.__battery = battery  # encapsulation (private attribute)

    def make_call(self, number):
        print(f"Calling {number} from {self.device_info()}...")

    def browse_internet(self):
        print(f"Browsing the internet on {self.device_info()}")

    def get_battery(self):
        return f"{self.device_info()} has {self.__battery}% battery left"

# Example Usage
phone1 = Smartphone("Apple", "iPhone 15", "256GB", 85)
phone2 = Smartphone("Samsung", "Galaxy S24", "512GB", 72)

phone1.make_call("+123456789")
phone2.browse_internet()

print(phone1.get_battery())
print(phone2.device_info())


#Activity 2: Polymorphism Challenge

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement this method")

class Car(Vehicle):
    def move(self):
        print("Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("Sailing on the water")

class Bicycle(Vehicle):
    def move(self):
        print("Pedaling on the path")

# Example Usage
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    v.move()   # Each prints differently (polymorphism)


