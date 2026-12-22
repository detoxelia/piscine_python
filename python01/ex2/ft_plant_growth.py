# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_plant_growth.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: elistrud <elistrud@student.42.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/12/07 19:10:06 by elistrud           #+#   #+#             #
#    Updated: 2026/12/07 19:10:07 by elistrud          ###  ########.fr       #
#                                                                             #
# ****************************************************************************#

class Plant:
    name: str
    height: float
    aged: int

    def show(self) -> None:
        print(
            f"{self.name}: {round(self.height, 1)}cm, "
            f"{self.aged} days old"
        )

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)

    def age(self) -> None:
        self.aged += 1


day: int = 1

rose = Plant()
rose.name = "Rose"
rose.height = 15.0
rose.aged = 20

calc: float = rose.height

if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose.show()

    while day <= 7:
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()
        day += 1

    print(f"growth this week: {round(rose.height - calc, 1)}cm")
