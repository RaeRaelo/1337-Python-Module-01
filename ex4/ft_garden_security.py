class SecurePlant:
    """
    Blueprint for a secure plant with height and age validation
    """
    def __init__(self, name):
        """ _initialize secure plant

        Args:
            name (str): _name of the plant_
        """
        self.name = name
        self.__height = 0
        self.__age = 0

    def set_height(self, height):
        """ _set height with validation_

        Args:
            height (int): _height in cm_
        """
        if (height > 0):
            self.__height = height
            print(f"Height updated: {height}cm [OK]")
        else:
            print(f"\nInvalid operation attempted: height {height} [REJECTED]")
            print("Security: Negative height rejected\n")

    def set_age(self, age):
        """ _set age with validation_
        Args:
            age (int): _age in days_
        """
        if (age > 0):
            self.__age = age
            print(f"Age updated: {age} days [OK]")
        else:
            print(f"\nInvalid operation attempted: Age {age} days [REJECTED]")
            print("Security: Negative age rejected\n")

    def get_age(self):
        """ _prints out age of plant_"""
        print(f"{self.name} Age: {self.__age} days")

    def get_height(self):
        """ _prints out height of plant_"""
        print(f"{self.name} Height: {self.__height}cm")


p1 = SecurePlant("Rose")
print("== Garden Security System ==")
print(f"Plant created: {p1.name}")
p1.set_height(25)
p1.set_age(30)
p1.set_height(-5)
p1.get_age()
p1.get_height()
