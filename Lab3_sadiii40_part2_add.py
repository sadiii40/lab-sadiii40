"""
Program: Lab3_username_add.py
Author: Sadikshya
Purpose: Import camping list, add 5 more items, and print in reverse alphabetical order
Date: 2026-02-02
"""

#Import list from part 1
from Lab3_sadiii40_part1_lists import camping_items
#Adding 5 more items
camping_items.append("hat")
camping_items.append("raincoat")
camping_items.append("camera" )
camping_items.append("gloves")
camping_items.append("mat")
print(camping_items)

#Print reversed alphabetical list
print("Reversed alphabetical:", sorted(camping_items, reverse=True))
