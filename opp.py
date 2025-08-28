# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Brand: {self.brand}, Model: {self.model}"

# Child class inheriting from Device
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # Inherit attributes from Device
        self.storage = storage
        self.__battery = battery   # Encapsulation (private attribute)

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        print(f"🔋 Battery charged to {self.__battery}%")

    def use(self, hours):
        usage = hours * 10
        if self.__battery - usage >= 0:
            self.__battery -= usage
            print(f"📱 Used phone for {hours} hrs. Battery left: {self.__battery}%")
        else:
            print("⚠️ Battery too low!")

    def get_battery(self):
        return self.__battery


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S24", "256GB", 80)
phone2 = Smartphone("Apple", "iPhone 15", "512GB", 50)

print(phone1.device_info())
phone1.use(3)
phone1.charge(15)

print(phone2.device_info())
phone2.use(6)

Polymorphism Challenge
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement this method")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road...")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky...")

class Boat(Vehicle):
    def move(self):
        print("⛵ Sailing on water...")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()   # Each one responds differently
