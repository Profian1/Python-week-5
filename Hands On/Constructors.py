'''
Constructors: The _init_ Method and Instant Variables
You go to the shop and buy Car 1. You tell the shopkeeper:
👉 “I want a blue Sedan.”

Then you buy Car 2 and say:
👉 “I want a red SUV.”

Now you have two different cars. One is blue, one is red.

💡 What the __init__ (constructor) does

Think of __init__ like the car factory worker who asks:
👉 “What color do you want? What model do you want?”
And then builds your car with those details.

🧸 Instance variables

color and model are like stickers on each car.

Car 1 has stickers that say “blue” and “Sedan.”

Car 2 has stickers that say “red” and “SUV.”

Each car remembers its own stickers (attributes), so they don’t get mixed up.
'''
class Car:
    def _init_(self, color, model):
        self.color = color # Instance variable
        self.model = model  # Instance variable

#Creating Objects with Unique attributes
car1 = Car("blue", "Sedan")
car2 = Car("red", "SUV")

print (car1.color)  # Output: blue
print (car2.model)  # Output: SUV