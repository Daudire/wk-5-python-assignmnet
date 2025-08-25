# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def show_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)


# Child class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        # call parent constructor
        super().__init__(brand, model)
        self.os = os
        self.storage = storage
        self.battery = 100  # default value

    # method to make a call
    def make_call(self, name):
        print(f"Calling {name}...")

    # method to check battery
    def check_battery(self):
        print("Battery level:", self.battery, "%")


# create objects
phone1 = Smartphone("Samsung", "Galaxy A10", "Android", 64)
phone2 = Smartphone("Apple", "iPhone 12", "iOS", 128)

# use methods
phone1.show_info()
phone1.make_call("Festus")
phone1.check_battery()

print()  # spacing

phone2.show_info()
phone2.make_call("Daudi")
phone2.check_battery()
