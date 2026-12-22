# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_seed_inventory.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: elistrud <elistrud@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 14:50:26 by elistrud          #+#    #+#              #
#    Updated: 2026/12/07 14:50:26 by elistrud         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
	seed_type = seed_type.capitalize()
	if unit == "packets":
		print(seed_type, "seeds:", quantity, "packets available")
	elif unit == "grams":
		print(seed_type, "seeds:", quantity, "grams total")
	elif unit == "area":
		print(seed_type, "seeds:", "covers", quantity, "square meters")
	else:
		print("Unknown unit type")
