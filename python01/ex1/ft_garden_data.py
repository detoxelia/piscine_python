# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_garden_data.py                                  :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: elistrud <elistrud@student.42.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/12/07 18:04:13 by elistrud         #+#   #+#               #
#    Updated: 2026/12/07 18:05:54 by elistrud        ###  ########.fr         #
#                                                                             #
# ****************************************************************************#

class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name: str = name
        self.height: int = height
        self.age: int = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


rose = Plant("Rose", 15, 20)
sunflower = Plant("Sunflower", 90, 50)
cactus = Plant("Cactus", 150, 1000)


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()
