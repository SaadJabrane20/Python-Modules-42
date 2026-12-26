class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        if age < 0:
            self._age = 0
            print(f"{self.name}: Error, age can't be negative")
        else:
            self._age = age
        if height < 0:
            self._height = 0.0
            print(f"{self.name}: Error, height can't be negative")
        else:
            self._height = height

    def grow(self) -> None:
        self._height += 0.8

    def age(self) -> None:
        self._age += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def get_height(self) -> float:
        return self._height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self._height:.1f}cm, "
              f"{self._age} days old")


class Flower(Plant):
    def __init__(self, name: str, height: int,
                 age: int, color: str, bloomed: bool = False) -> None:
        super().__init__(name, height, age)
        self.color: str = color
        self.bloomed = bloomed

    def bloom(self) -> None:
        if not self.bloomed:
            self.bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self.bloomed:
            print(" Rose has not bloomed yet")
        else:
            print(" Rose is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int, shading: bool = False) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.shading = shading

    def produce_shade(self) -> None:
        if not self.shading:
            self.shading = True
        print(f"Tree Oak now produces a shade of {self._height:.1f}cm long"
              f" and {self.trunk_diameter:.1f}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: int, age: int, harvest_season: str,
                 nutritional_value: int = 0) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1

    def grow(self) -> None:
        self._height += 2.1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


if __name__ == "__main__":
    rose = Flower("Rose", 15, 30, "red")
    oak = Tree("Oak", 200, 365, 5)
    tomato = Vegetable("Tomato", 5, 10, "April")
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()
    print("=== Tree")
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()
    print("=== Vegetable")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()
