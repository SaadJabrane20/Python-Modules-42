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
    array = []
    array.append(Plant("Rose", 25.0, 30))
    array.append(Plant("Oak", 200.0, 365))
    array.append(Plant("Cactus", 5.0, 90))
    array.append(Plant("Sunflower", 80.0, 45))
    array.append(Plant("Fern", 15.0, 120))
    print("=== Plant Factory Output ===")
    for i in array:
        print("Created: ", end="")
        i.show()
