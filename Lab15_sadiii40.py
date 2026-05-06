"""
Program: Lab15- Plotting Cubic Numbers
Author: Sadikshya
Purpose: This program generates two separate plots for cubic numbers.
 Part 1 plots the first 5 cubes, and Part 2 plots the first 5000 cubes.
Date: 2026-05-05
"""

import matplotlib.pyplot as plt

#Part 1
input_values = [1, 2, 3, 4, 5]
cubes = [1, 8, 27, 64, 125]

fig, ax = plt.subplots()
ax.plot(input_values, cubes, linewidth=3)

ax.set_title("First 5 Cubes", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Cube of Value", fontsize=14)
ax.tick_params(labelsize=14)
 
plt.savefig('cubes_5.png', bbox_inches='tight')
plt.close()

#Part 2
input_values = list(range(1, 5001))
cubes = [x**3 for x in input_values]

fig, ax = plt.subplots()
ax.scatter(input_values, cubes, c=cubes, cmap=plt.cm.Blues, s=10,
           edgecolors='none')

ax.set_title("First 5000 Cubes", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Cube of Value", fontsize=14)
ax.tick_params(labelsize=14)

plt.savefig('cubes_5000.png', bbox_inches='tight')
plt.close()