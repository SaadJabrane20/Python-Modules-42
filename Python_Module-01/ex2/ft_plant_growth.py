class Plant:
    def __init__(self, name: str, height: float, aged: int) -> None:
        self.name: str = name
        self.height: float = height
        self.aged: int = aged

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {round(self.height, 1)}cm, "
              f"{self.aged} days old")

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self.aged += 1


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30)
    height = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"growth this week {round(rose.height - height, 1)}cm")
