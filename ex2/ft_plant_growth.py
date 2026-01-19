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
        self.p_age = age
        self.growth = 0
        self.da = 1

    def grow(self, growth_cm):
        """ _growth in cm_

        Args:
            growth_cm (int): _growth in cm_
        """
        self.height += growth_cm
        self.growth += growth_cm

    def age(self, days):
        """_age in days_
        Args:
            days (int): _age in days_
        """
        self.p_age += days
        self.da += days

    def display_plant_info(self):
        """ _display plant info_"""
        print(f"== Day {self.da} ==")
        print(f"{self.name}: {self.height}cm, {self.p_age} days old")


day = 1
p1 = GardenData("Rose", 25, 30)
for day in range(7):
    p1.display_plant_info()
    p1.grow(1)
    p1.age(1)
print(f"Growth this week +{p1.growth - 1}cm")
