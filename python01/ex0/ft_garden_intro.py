# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_garden_intro.py                                 :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: elistrud <elistrud@student.42.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/12/07 15:11:38 by elistrud          #+#    #+#             #
#    Updated: 2026/12/07 17:46:42 by elistrud         ###   ########.fr       #
#                                                                             #
# ****************************************************************************#

def ft_garden_intro() -> None:
    name: str = "Orchidées"
    height: str = "50cm"
    age: str = "15 years"

    print("=== Welcome to My Garden ===")
    print("Plant:", name)
    print("Height:", height)
    print("Age:", age)
    print("=== End of Program ===")


if __name__ == "__main__":
    ft_garden_intro()
