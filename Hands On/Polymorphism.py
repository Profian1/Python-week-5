'''
Imagine you and your friends all have a toy microphone 🎙️.
When Dog talks into it, the sound is: Woof! 🐶
When Cat talks into it, the sound is: Meow! 🐱
But you all pressed the same button: speak()

That is polymorphism — the same method name, but different behaviors depending on who is using it.
'''
#Defining classes with the same method name
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

# Polymorphism: same method name, different actions
for animal in [Dog(), Cat()]:
    print(animal.speak())
# Output:
#Woof!
#Meow!
'''
Dog’s speak() = “Woof!” 🐶

Cat’s speak() = “Meow!” 🐱

Same command (speak) → but different results depending on the object.
'''