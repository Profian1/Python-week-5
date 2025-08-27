# Defining a class called Smartphone
class Phone:
    def __init__(self, model, brand, storage):
        # Atributes
        self.model = model  # Instance variable for model
        self.brand = brand  # Instance variable for brand
        self.storage = storage  # Instance variable for storage
        self.__battery = 100 # private attribute
      #methods 


    def check_battery(self):
        print(f"Battery level: {self.__battery}%")

    def use_battery(self, amount):
        if self.__battery - amount >= 0:
            self.__battery -= amount
        else:
            self.__battery = 0
        self.check_battery()

# Child class (inheritance + polymorphism)
class SmartPhone(Phone):
    def __init__(self, model, brand, storage, os):
        super().__init__(model, brand, storage)  # Inherit brand and model from Phone
        self.os = os

    # Polymorphism: same method name, different behavior
    def call(self, number):
        print(f"Video calling {number} on {self.model} {self.brand} using {self.os}! 🎥📱")


# Create objects
phone1 = Phone("iphone13", "Apple", "256gb")
phone2 = SmartPhone("S24 Ultra", "Samsung","1tb", "Android")



phone1.check_battery()
phone1.use_battery(30)          # Reduce battery

