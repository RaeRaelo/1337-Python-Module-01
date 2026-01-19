class GardenData:
    """Blueprint for garden data"""
    def __init__(self, name, height, age):
        """initialize garden data

        Args:
            name (str): _name of the plant_
            height (int): _height in cm_
            age (int): _age in days_
        """
        self.name = name
        self.height = height
        self.age = age


p1 = GardenData("Rose", 25, 30)
p2 = GardenData("Sunflower", 80, 45)
p3 = GardenData("Cactus", 15, 120)
print("== Garden Plant Registry==")
print(f"{p1.name}:, {p1.height}cm, {p1.age} days")
print(f"{p2.name}:, {p2.height}cm, {p2.age} days")
print(f"{p3.name}:, {p3.height}cm, {p3.age} days")
