class Plant:
    """Blueprint for plant"""
    def __init__(self, name, StartingHeight, StartingAge):
        """initialize plant
        Args:
            name (str): _name of the plant_
            StartingHeight (int): _height in cm_
            StartingAge (int): _age in days_
        """
        self.name = name
        self.height = StartingHeight
        self.age = StartingAge


p1 = Plant("Rose", 25, 30)
p2 = Plant("Oak", 200, 365)
p3 = Plant("Cactus", 5, 90)
p4 = Plant("Sunflower", 80, 45)
p5 = Plant("Fern", 15, 120)
count = 0
all_plant = [p1, p2, p3, p4, p5]
print("=== Plant Facory Output ===")
for plant in all_plant:
    count += 1
    print(f"Created: {plant.name} ({plant.height}cm, {plant.age} days)")
print(f"Total plants created: {count}")
