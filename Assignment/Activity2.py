class car:
    def move(self):
        return "driving"

class plane:
    def move(self):
        return "Flying"

class boat:
    def move(self):
        return "sailing"

class train:
    def move(self):
        return "choo Choo on the tracks"

class bike:
    def move(self):
        return "Pedalling"

class rocket:
    def move(self):
        return "Blasting into space"

for vehicle in[car(), plane(), boat(), train(), bike(), rocket()]:
    print (vehicle.move())