"""
Program: Lab3_username_replace.py
Author: Sadi
Purpose: Replace an item with 'binoculars' and print list using slices
Date: 2026-02-02
"""

from Labs.Lab3_sadiii40_part2_add import camping_items

#Replacing an item
camping_items[3]= "binoculars"

#Find index of binoculars
index_binoculars = camping_items.index("binoculars")

#Print slices
print("Before binoculars:", camping_items[:index_binoculars])
print("Binoculars:", camping_items[index_binoculars])
print("After binoculars:", camping_items[index_binoculars + 1:])