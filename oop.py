import math
from abc import ABC, abstractmethod



class Person:
    def set_age(self, age):
        self._age = age
        if age < 0:
            print("Wrong Age")
            self._age = age

    def get_age(self):
        return self._age


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("I am animal")

class Dog(Animal):
    def speak(self):
        return ("Woof")

class Cat(Animal):
    def speak(self):
        return ("Meow")

dog = Dog("Buddy")
cat = Cat("Kitty")

print(dog.name, dog.speak())
print(cat.name, cat.speak())


class Vehicle():
    def move(self):
        return "Vehicle is moving"

class Car(Vehicle):
    def move(self):
        return "Car is driving"

class bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedaling"
def move(vehicle):
    return vehicle.move()
car = Car()
bike = bicycle()

print(move(car))
print(move(bike))

@abstractmethod
class Shape:
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.height * self.width
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius * self.radius

rect = Rectangle(10, 5)
circle = Circle(7)

print(rect.area())
print(circle.area())
