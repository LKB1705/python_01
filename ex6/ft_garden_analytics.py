class Plant:
    class Stats:
        def __init__(self) -> None:
            self.__grow = 0
            self.__age = 0
            self.__show = 0

        def count_grow(self) -> None:
            self.__grow += 1

        def count_age(self) -> None:
            self.__age += 1

        def count_show(self) -> None:
            self.__show += 1

        def get_grow(self) -> int:
            return self.__grow

        def get_age(self) -> int:
            return self.__age

        def get_show(self) -> int:
            return self.__show

        def display(self) -> None:
            print(
                f"Stats: {self.__grow} grow, {self.__age} age, "
                f"{self.__show} show"
            )

    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self._height = 0.0
        self._age = 0
        self._stats = self.Stats()
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
        else:
            self._height = height + 0.0
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
        else:
            self._age = age

    @staticmethod
    def is_older_than_year(age_days: int) -> bool:
        return age_days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)

    def show(self) -> None:
        self._stats.count_show()
        print(
            f"{self.name}: {round(self._height, 1)}cm, "
            f"{self._age} days old"
        )

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height + 0.0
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

    def get_stats(self) -> "Plant.Stats":
        return self._stats

    def age(self, days: int) -> None:
        self._stats.count_age()
        self._age += days

    def grow(self, amount: float) -> None:
        self._stats.count_grow()
        self._height += amount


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
            print(f" {self.name} has not bloomed yet")
        else:
            print(f" {self.name} is blooming beautifully!")

    def bloom(self) -> None:
        self.has_bloom = True


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self.__shade = 0

        def count_shade(self) -> None:
            self.__shade += 1

        def get_shade(self) -> int:
            return self.__shade

        def display(self) -> None:
            super().display()
            print(f" {self.__shade} shade")

    _stats: "Tree.Stats"

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
        has_shade: bool,
    ):
        super().__init__(name, height, age)
        self.trunk = trunk_diameter + 0.0
        self.has_shade = has_shade

    def show(self) -> None:
        if not self.has_shade:
            super().show()
            print(f" Trunk diameter: {self.trunk}cm")
        else:
            print(
                f"Tree {self.name} now produces a shade of "
                f"{round(self._height, 1)}cm long and {self.trunk}cm wide."
            )

    def produce_shade(self) -> None:
        self._stats.count_shade()
        self.has_shade = True


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        has_bloom: bool,
    ):
        super().__init__(name, height, age, color, has_bloom)
        self.seeds = 0

    def bloom(self, seeds: int = 42) -> None:
        super().bloom()
        self.seeds = seeds

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.get_stats().display()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    for days in (30, 400):
        print(
            f"Is {days} days more than a year? -> "
            f"{Plant.is_older_than_year(days)}"
        )
    print()

    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red", False)
    rose.show()
    display_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    display_statistics(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5, False)
    oak.show()
    display_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    oak.show()
    display_statistics(oak)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow", False)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_statistics(sunflower)
    print()

    print("=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    display_statistics(unknown)
