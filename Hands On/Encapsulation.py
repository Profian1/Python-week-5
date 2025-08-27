'''
Imagine you have a secret box of chocolates hidden under your bed.
You don’t want anyone else to touch it directly.
Instead, you say: “If you want a chocolate, ask me nicely and I’ll give you one.”

This way:
Nobody can steal chocolates behind your back.
You control how and when chocolates are taken.
That’s Encapsulation — hiding the important stuff and only giving access through safe doors (methods).
'''
#Defining a class with encapsulation
class SecretStash:
    def __init__(self):
        self.__chocolates = 10  # Private (hidden) chocolates

    def take_chocolate(self):
        if self.__chocolates > 0:  # Check if chocolates are available
            self.__chocolates -= 1 # Take one chocolate
            print("One chocolate taken!")
        else:
            print("No chocolates left 😢")

stash = SecretStash() # Create an object of SecretStash
stash.take_chocolate()  # ✅ Allowed, through the method

'''
Notice the __chocolates has two underscores → that makes it private 
(can’t be accessed directly like stash.__chocolates).

Encapsulation = locking things inside the class.
Methods (like take_chocolate) = the only way to safely use what’s inside.
'''