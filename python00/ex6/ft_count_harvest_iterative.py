# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: elistrud <elistrud@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/07 14:50:10 by elistrud          #+#    #+#              #
#    Updated: 2026/12/07 14:50:10 by elistrud         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
    days = int(input("Days until harvest:"))
    dayscounted = 1
    while dayscounted <= days:
        print("Day", dayscounted)
        dayscounted += 1
    print("Harvest time!")
