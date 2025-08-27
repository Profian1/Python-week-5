'''
Imagine your parent has brown eyes 👀.
You are their child, and you also get brown eyes automatically (you inherited it).
You didn’t need to ask for them or copy anything — you just got them for free! 🎁

--This is how inheritance works in programming with classes.--

Vehicle is the parent class. It knows how to build something with wheels.
Car is the child class. 
It doesn’t say anything new yet, but it automatically gets the parent’s power (the wheels feature).
When you make a Car(4), it’s like saying:
👉 “I want a car with 4 wheels.”
And since Car is a child of Vehicle, it inherits the ability to store wheels.

'''
class Vehicle:
    def __init__(self, wheels):
        self.wheels = wheels   # All vehicles have wheels!

class Car(Vehicle):   # Car is a type of Vehicle
    pass              # Doesn’t add anything new (yet)

car = Car(4)          # Build a car with 4 wheels
print(car.wheels)     # Says: 4

#Parent class (Vehicle) = the parent with traits (like wheels).
#Child class (Car) = the kid that inherits those traits (gets wheels for free).