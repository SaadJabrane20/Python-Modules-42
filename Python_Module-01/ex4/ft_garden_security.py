class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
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
        self._height += 0.8

    def age(self) -> None:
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
        print(f"{self._name.capitalize()}: {round(self._height, 1)}cm, "
              f"{self._age} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    print("Plant created: ", end="")
    rose = Plant("Rose", 15.0, 10)
    rose.show()
    print()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-1)
    rose.set_age(-1)
    print()
    print("Current state: ", end="")
    rose.show()
