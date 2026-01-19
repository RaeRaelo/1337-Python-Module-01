class Plant:
    """Blueprint for plant type"""
    def __init__(self, name, height, age):
        """initialize plant type
        Args:
            name (str): _name of the plant_
            height (int): _height in cm_
            age (int): _age in days_
        """
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    """Blueprint for flower plant type"""
    def __init__(self, color, name, height, age):
        """initialize flower plant type
        Args:
            color (str): _color of the flower_
            name (str): _name of the plant_
            height (int): _height in cm_
            age (int): _age in days_
        """
        self.color = color
        super().__init__(name, height, age)

    def bloom(self):
        """ _prints out blooming message_"""
        print(f"{self.name} is blooming beautifully\n")


class Tree(Plant):
    """Blueprint for tree plant type"""
    def __init__(self, trunk_diameter, name, height, age):
        """initialize tree plant type
        Args:
            trunk_diameter (str): _trunk diameter in cm_
            name (str): _name of the plant_
            height (int): _height in cm_
            age (int): _age in days_
        """
        self.t_diameter = trunk_diameter
        super().__init__(name, height, age)

    def produce_shade(self):
        """ _prints out shade area provided by the tree_"""
        shade_area = int(self.t_diameter) * 3
        print(f"{self.name} provides {shade_area} square meters of shade\n")


class Vegetable(Plant):
    """Blueprint for vegetable plant type"""
    def __init__(self, harvest_season, nutritional_value, name, height, age):
        """initialize vegetable plant type
        Args:
            harvest_season (str): _harvest season of the vegetable_
            nutritional_value (str): _nutritional value of the vegetable_
            name (str): _name of the plant_
            height (int): _height in cm_
            age (int): _age in days_
        """
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        super().__init__(name, height, age)


p1 = Flower("red", "Rose", 25, 30)
p11 = Flower("yellow", "Tulip", 20, 25)
p2 = Tree("50", "Oak", 500, 1825)
p22 = Tree("30", "Maple", 300, 1095)
p3 = Vegetable("summer", "vitamin C", "Tomato", 80, 90)
p33 = Vegetable("fall", "fiber", "Pumpkin", 100, 120)
print("=== Garden Plant Types ===\n")
print(f"{p1.name} (Flower): {p1.height}cm, {p1.age} days, {p1.color} color")
p1.bloom()
print(f"{p2.name} (Tree): {p2.height}cm, {p2.age} days, {p2.t_diameter}cm "
      "diameter")
p2.produce_shade()
print(f"{p3.name} (Vegetable): {p3.height}cm, {p3.age} days,"
      f" {p3.harvest_season} harvest")
print(f"Tomato is rich in {p3.nutritional_value}")
