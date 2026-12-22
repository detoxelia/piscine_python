# ***************************************************************************#
#                                                                            #
#                                                         :::      ::::::::  #
#    ft_plant_types.py                                  :+:      :+:    :+:  #
#                                                     +:+ +:+         +:+    #
#    By: elistrud <elistrud@student.42.fr>          +#+  +:+       +#+       #
#                                                 +#+#+#+#+#+   +#+          #
#    Created: 2026/12/07 22:23:32 by elistrud          +#  +#                #
#    Updated: 2026/12/07 22:23:33 by elistrud         ## #######.fr  	     #
#                                                                            #
# ***************************************************************************#

class Plant:
    def __init__(self, name: str, height: float, aged: int) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._aged: int = 0
        self.set_height(height)
        self.set_aged(aged)

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._aged} days old")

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


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        aged: int,
        color: str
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
        self.show()


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        aged: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, aged)
        self.trunk_diameter: float = trunk_diameter
        self._produces_shade: bool = False

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self._produces_shade = True
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        aged: int,
        harvest_season: str
    ) -> None:
        super().__init__(name, height, aged)
        self.harvest_season: str = harvest_season
        self.nutritional_value: int = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

    def grow(self) -> None:
        self._height += 2.1
        self.nutritional_value += 1

    def age(self) -> None:
        self._aged += 1
        self.nutritional_value += 1


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    # Flower
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()

    print("[asking the rose to bloom]")
    rose.bloom()

    # Tree
    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()

    print("[asking the oak to produce shade]")
    oak.produce_shade()

    # Vegetable
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    tomato.show()

    print("[make tomato grow and age for 20 days]")
    for day in range(20):
        tomato.grow()
        tomato.age()

    tomato.show()
