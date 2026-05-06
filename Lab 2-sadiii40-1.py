"""
Docstring for Lab 2-sadii40-1
Program Name: Restaurant Tip Calculator
Author: Sadikshya
Purpose: This program calculates 15% and 20% tip amounts based on a dinner bill.
Starter Code: None 
Date: 01/27/2026
"""

#Asking user for the bill total
bill_total = float(input("Enter the total amount of dinner bill: $"))

#Calculating tips
tip_15 = bill_total * 0.15
tip_20 = bill_total * 0.20

#Calculating totals including tip
total_15 = bill_total + tip_15
total_20 = bill_total + tip_20

#Printing results with f-strings
print(f"15% tip amount: ${tip_15:.2f}")
print(f"Total with 15% tip:${total_15:.2f}")
print(f"20% tip amount: ${tip_20:.2f}")
print(f"Total with 20% tip: ${total_20:.2f}")