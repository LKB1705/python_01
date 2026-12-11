class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self._height = 0.0
        self._age = 0
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
        else:
            self._height = float(height)
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
        else:
            self._age = age

    def show(self) -> None:
        print(
            f"{self.name}: {round(self._height, 1)}cm, "
            f"{self._age} days old"
        )

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = float(height)
            print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def get_older(self) -> None:
        self._age += 1

    def grow(self) -> None:
        self._height += 2.1


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        has_bloom: bool,
    ):
        super().__init__(name, height, age)
        self.color = color
        self.has_bloom = has_bloom

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self.has_bloom:
            print(" Rose has not bloomed yet")
        else:
            print(" Rose is blooming beautifully!")

    def bloom(self) -> None:
        print("[asking the rose to bloom]")
        self.has_bloom = True


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
        has_shade: bool,
    ):
        super().__init__(name, height, age)
        self.trunk = trunk_diameter
        self.has_shade = has_shade

    def show(self) -> None:
        if not self.has_shade:
            super().show()
            print(f" Trunk diameter: {self.trunk}")
        else:
            print(
                f"Tree Oak now produces a shade of {self._height}cm long "
                f"and {self.trunk}cm wide."
            )

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        self.has_shade = True


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        season: str,
        nutri: int,
    ):
        super().__init__(name, height, age)
        self.season = season
        self.nutri = nutri

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.season}")
        print(f" Nutritional value: {self.nutri}")

    def grow(self) -> None:
        days = 20
        print(f"[make tomato grow and age for {days} days]")
        for _ in range(days):
            super().get_older()
            super().grow()
        self.nutri = days


if __name__ == "__main__":
    flower = Flower("Rose", 15, 10, "red", False)
    tree = Tree("Oak", 200, 365, 5, False)
    vegetable = Vegetable("Tomato", 5, 10, "April", 0)
    print("=== Garden Plant Type ===")
    print("=== Flower")
    flower.show()
    flower.bloom()
    flower.show()
    print()
    print("=== Tree")
    tree.show()
    tree.produce_shade()
    tree.show()
    print()
    print("=== Vegetable")
    vegetable.show()
    vegetable.grow()
    vegetable.show()
