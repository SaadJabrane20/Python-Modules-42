class Plant:
    class Statistics:
        def __init__(self) -> None:
            self.grow_calls = 0
            self.age_calls = 0
            self.show_call = 0

        def display(self) -> None:
            print(f"Stats: {self.grow_calls} grow, {self.age_calls} age,"
                  f" {self.show_call} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name
        self.stats = Plant.Statistics()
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
        self.stats.grow_calls += 1
        self._height += 0.8

    def age(self) -> None:
        self.stats.age_calls += 1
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
        self.stats.show_call += 1
        print(f"{self.name.capitalize()}: {self._height:.1f}cm, "
              f"{self._age} days old")

    @staticmethod
    def check_age(n: int) -> None:
        print(f"Is {n} days more than a year? -> {n > 365}")

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float,
                 age: int, color: str, bloomed: bool = False) -> None:
        super().__init__(name, height, age)
        self.stats = Flower.Statistics()
        self.color: str = color
        self.bloomed = bloomed

    def bloom(self) -> None:
        if not self.bloomed:
            self.bloomed = True

    def grow(self):
        self.stats.grow_calls += 1
        self._height += 8

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color.capitalize()}")
        if not self.bloomed:
            print(f" {self.name.capitalize()} has not bloomed yet")
        else:
            print(f" {self.name.capitalize()} is blooming beautifully!")


class Tree(Plant):
    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self.shade = 0

        def display(self):
            super().display()
            print(f" {self.shade} shade")

    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int, shading: bool = False) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: int = trunk_diameter
        self.shading: bool = shading
        self.stats: Tree.Statistics = Tree.Statistics()

    def produce_shade(self) -> None:
        self.stats.shade += 1
        if not self.shading:
            self.shading = True
        print(f"Tree {self.name} now produces a"
              f" shade of {self._height:.1f}cm long"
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


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 bloomed: bool = False, seed: int = 0) -> None:
        super().__init__(name, height, age, color, bloomed)
        self.seed = seed
        self.stats = Seed.Statistics()

    def bloom(self) -> None:
        self.seed += 42
        super().bloom()

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seed}")


def display(plant: Plant) -> None:
    print(f"[statistics for {plant.name.capitalize()}]")
    plant.stats.display()


if __name__ == "__main__":
    rose = Flower("rose", 15, 10, "Red")
    oak = Tree("oak", 200, 365, 5)
    sunflower = Seed("sunflower", 80, 45, "Yellow")
    plant = Plant.anonymous()
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.check_age(30)
    Plant.check_age(400)
    print()
    print("=== Flower")
    rose.show()
    display(rose)
    print(f"[asking the {rose.name} to grow and bloom]")
    rose.bloom()
    rose.grow()
    rose.show()
    display(rose)
    print()
    print("=== Tree")
    oak.show()
    display(oak)
    print(f"[asking the {oak.name} to produce shade]")
    oak.produce_shade()
    display(oak)
    print()
    print("=== Seed")
    sunflower.show()
    print(f"[make {sunflower.name} grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display(sunflower)
    print()
    print("=== Anonymous")
    plant.show()
    display(plant)
