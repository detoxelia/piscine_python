class Plant:
    class PlantStats:
        def __init__(self) -> None:
            self.__grow_count: int = 0
            self.__age_count: int = 0
            self.__show_count: int = 0

        def add_grow(self) -> None:
            self.__grow_count += 1

        def add_age(self) -> None:
            self.__age_count += 1

        def add_show(self) -> None:
            self.__show_count += 1

        def display(self) -> None:
            print(
                f"Stats: {self.__grow_count} grow, "
                f"{self.__age_count} age, "
                f"{self.__show_count} show"
            )

    def __init__(
        self, name: str, height: float, aged: int
    ) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._aged: int = 0
        self.set_height(height)
        self.set_aged(aged)
        self._stats: Plant.PlantStats = self.PlantStats()

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)

    def show(self) -> None:
        self._stats.add_show()
        print(
            f"{self._name}: {self._height:.1f}cm, "
            f"{self._aged} days old"
        )

    def set_height(self, height: float) -> None:
        if height < 0:
            print("Error: height cannot be negative")
        else:
            self._height = height

    def set_aged(self, aged: int) -> None:
        if aged < 0:
            print("Error: age cannot be negative")
        else:
            self._aged = aged

    def grow(self) -> None:
        self._height += 8
        self._stats.add_grow()

    def age(self) -> None:
        self._aged += 1
        self._stats.add_age()


class Flower(Plant):
    def __init__(
        self, name: str, height: float,
        aged: int, color: str
    ) -> None:
        super().__init__(name, height, aged)
        self.color: str = color
        self._bloomed: bool = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self._bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")

    def bloom(self) -> None:
        self._bloomed = True


class Tree(Plant):
    def __init__(
        self, name: str, height: float,
        aged: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, aged)
        self.trunk_diameter: float = trunk_diameter
        self._shade_count: int = 0

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self._shade_count += 1
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )


class Seed(Flower):
    def __init__(
        self, name: str, height: float,
        aged: int, color: str
    ) -> None:
        super().__init__(name, height, aged, color)
        self._seeds: int = 0

    def bloom(self) -> None:
        self._bloomed = True
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


def display_plant_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant._stats.display()
    if isinstance(plant, Tree):
        print(f"{plant._shade_count} shade")


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(
        "Is 30 days more than a year? ->",
        Plant.is_older_than_year(30)
    )
    print(
        "Is 400 days more than a year? ->",
        Plant.is_older_than_year(400)
    )

    print("\n")

    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    display_plant_statistics(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_plant_statistics(rose)

    print("\n")

    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    display_plant_statistics(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_plant_statistics(oak)

    print("\n")

    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()

    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_plant_statistics(sunflower)

    print("\n")

    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    display_plant_statistics(anonymous)
