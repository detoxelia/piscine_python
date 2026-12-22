# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_plant_factory.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: elistrud <elistrud@student.42.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/12/07 21:10:56 by elistrud          #+#   #+#              #
#    Updated: 2026/12/07 21:10:58 by elistrud         ###  ########.fr        #
#                                                                             #
# ****************************************************************************#

class Plant:
    def __init__(self, name: str, height: float, aged: int) -> None:
        self.name: str = name
        self.height: float = height
        self.aged: int = aged

    def show(self) -> None:
        print(
            f"Created: {self.name}: "
            f"{round(self.height, 1)}cm, {self.aged} days old"
        )


rose = Plant("Rose", 25, 30)
oak = Plant("Oak", 200, 365)
cactus = Plant("Cactus", 5, 90)
sunflower = Plant("Sunflower", 80, 45)
fern = Plant("Fern", 15, 120)


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose.show()
    oak.show()
    cactus.show()
    sunflower.show()
    fern.show()
