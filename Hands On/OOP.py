#Class: The blueprint or prototype, like a recipe 🍲! Defines the structure for creating objects.
#Object: A specific instance of a class. Think of it as a cake made from that recipe 🎂.
#Attributes: Characteristics or properties of an object, like the color of a car.
#Methods: Actions or behaviors that the object can perform (e.g., drive() for a car).

'''
Class = the factory’s recipe for making a toy.
👉 Example: “This is how we build a car toy.”

Object = the actual toy you make from the recipe.
👉 Example: You make one red toy car from the recipe.

Attributes = the toy’s features.
👉 Example: The car is red.

Methods = the toy’s superpowers (what it can do).
👉 Example: The car can drive 🚗💨.
'''
#Defining a class
class Car:
    color = "red"  # Attribute

    # Method
    def drive(self):
        print("The car is driving")

#Creating an object (instance of the class)
my_car = Car()
print(my_car.color)  # Accessing attribute
my_car.drive()       # Calling method

