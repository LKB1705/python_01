class Plant:

    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.age} days old")

    def get_older(self) -> None:
        self.age += 1

    def grow(self) -> None:
        self.height += 0.8


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.get_older()
        rose.grow()
        rose.show()
    print(f"Growth this week: {round(0.8 * i, 1)}cm")
