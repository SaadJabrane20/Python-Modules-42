class Plant:
    class Statistics:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_call = 0

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, {self._age_calls} age,"
                  f" {self._show_call} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._stats: Plant.Statistics = Plant.Statistics()
        if age < 0:
            self._age = 0
            print(f"{self._name}: Error, age can't be negative")
        else:
            self._age = age
        if height < 0:
            self._height = 0.0
            print(f"{self._name}: Error, height can't be negative")
        else:
            self._height = height

    def grow(self) -> None:
        self._stats._grow_calls += 1
        self._height += 0.8

    def age(self) -> None:
        self._stats._age_calls += 1
        self._age += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def get_height(self) -> float:
        return self._height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        self._stats._show_call += 1
        print(f"{self._name.capitalize()}: {round(self._height, 1)}cm, "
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
        self._stats: Flower.Statistics = Flower.Statistics()
        self._color: str = color
        self._bloomed: bool = bloomed

    def bloom(self) -> None:
        if not self._bloomed:
            self._bloomed = True

    def grow(self) -> None:
        self._stats._grow_calls += 1
        self._height += 8

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if not self._bloomed:
            print(f" {self._name.capitalize()} has not bloomed yet")
        else:
            print(f" {self._name.capitalize()} is blooming beautifully!")


class Tree(Plant):
    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self._shade: int = 0

        def display(self) -> None:
            super().display()
            print(f" {self._shade} shade")

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float, shading: bool = False) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter
        self._shading: bool = shading
        self._stats: Tree.Statistics = Tree.Statistics()

    def produce_shade(self) -> None:
        self._stats._shade += 1
        if not self._shading:
            self._shading = True
        print(f"Tree {self._name.capitalize()} now produces a"
              f" shade of {round(self._height, 1)}cm long"
              f" and {round(self._trunk_diameter, 1)}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 1)}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, harvest_season: str,
                 nutritional_value: int = 0) -> None:
        super().__init__(name, height, age)
        self._harvest_season: str = harvest_season
        self._nutritional_value: int = nutritional_value
        self._stats: Plant.Statistics = Vegetable.Statistics()

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1

    def grow(self) -> None:
        self._stats._grow_calls += 1
        self._height += 2.1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str,
                 bloomed: bool = False, seed: int = 0) -> None:
        super().__init__(name, height, age, color, bloomed)
        self._seed: int = seed
        self._stats: Plant.Statistics = Seed.Statistics()

    def bloom(self) -> None:
        if not self._bloomed:
            self._seed += 42
        super().bloom()

    def age(self):
        self._age += 20
        self._stats._age_calls += 1

    def grow(self) -> None:
        self._stats._grow_calls += 1
        self._height += 30

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seed}")


def display(plant: Plant) -> None:
    print(f"[statistics for {plant._name.capitalize()}]")
    plant._stats.display()


if __name__ == "__main__":
    rose = Flower("rose", 15.0, 10, "red")
    oak = Tree("oak", 200.0, 365, 5.0)
    sunflower = Seed("sunflower", 80.0, 45, "yellow")
    plant = Plant.anonymous()
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.check_age(30)
    Plant.check_age(400)
    print()
    print("=== Flower")
    rose.show()
    display(rose)
    print(f"[asking the {rose._name} to grow and bloom]")
    rose.bloom()
    rose.grow()
    rose.show()
    display(rose)
    print()
    print("=== Tree")
    oak.show()
    display(oak)
    print(f"[asking the {oak._name} to produce shade]")
    oak.produce_shade()
    display(oak)
    print()
    print("=== Seed")
    sunflower.show()
    print(f"[make {sunflower._name} grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display(sunflower)
    print()
    print("=== Anonymous")
    plant.show()
    display(plant)
