# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_garden_security.py                              :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: elistrud <elistrud@student.42.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/12/07 22:00:05 by elistrud           #+#   #+#             #
#    Updated: 2026/12/07 22:00:06 by elistrud          ###  ########.fr       #
#                                                                             #
# ****************************************************************************#

class Plant:
    def __init__(self, name: str, height: float, aged: int) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._aged: int = 0
        self.set_height(height)
        self.set_aged(aged)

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

    def get_height(self) -> float:
        return self._height

    def get_aged(self) -> int:
        return self._aged

    def show(self) -> None:
        print(
            f"{self._name}: {self._height}cm, "
            f"{self._aged} days old"
        )


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = Plant("Rose", 25, 30)
    oak = Plant("Oak", 200, 365)
    cactus = Plant("Cactus", 5, 90)

    rose.show()
    oak.show()
    cactus.show()

    print("\n=== Testing Security ===")

    rose.set_height(-10)
    rose.set_aged(-5)

    print("Rose height:", rose.get_height())
    print("Rose age:", rose.get_aged())
