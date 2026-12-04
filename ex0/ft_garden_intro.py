class Plant:

    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print("=== Wlcome to My Garden ===")
        print(f"Plant: {plant.name}")
        print(f"Height: {plant.height} cm")
        print(f"Age: {plant.age} days")
        print("=== End of Program ===")


if __name__ == "__main__":
    plant = Plant("Rose", 25, 30)
    plant.show()
