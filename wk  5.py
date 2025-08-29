# Assignment 1: Design Your Own Class 🏗️

class Device:  # Parent class
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


class Smartphone(Device):  # Child class inheriting from Device
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # Call parent constructor
        self.os = os
        self.storage = storage

    def call(self, number):
        print(f" Calling {number} from {self.device_info()}")

    def install_app(self, app_name):
        print(f"⬇ Installing {app_name} on {self.device_info()}")

    def phone_info(self):
        return f"{self.device_info()} | OS: {self.os}, Storage: {self.storage}GB"


# Create smartphone objects
phone1 = Smartphone("Apple", "iPhone 14", "iOS", 256)
phone2 = Smartphone("Samsung", "Galaxy S23", "Android", 512)

print(phone1.phone_info())
phone1.call("+123456789")
phone2.install_app("WhatsApp")

# Activity 2: Polymorphism Challenge 

class Vehicle:
    def move(self):
        pass  # Placeholder for polymorphism


class Car(Vehicle):
    def move(self):
        print(" Driving")


class Plane(Vehicle):
    def move(self):
        print(" Flying")


class Boat(Vehicle):
    def move(self):
        print(" Sailing")


# Demonstration of polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
