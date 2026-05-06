"""
Program Name: Lab6- UPC Validator
Author: Sadikshya
Purpose: To check if a 12-digit code is valid.
Date: 03/08/2026
"""

#Function to calculate the check digit
def find_UPC(first11):
    odd_sum = 0      #sum of digits in odd positions
    even_sum = 0     #sum of digits in even positions

    for i in range(11):
        digit = int(first11[i])
        if i % 2 == 0:    #odd position
            odd_sum += digit
        else:             #even position
            even_sum += digit

    total = (odd_sum * 3) + even_sum
    check_digit = (10 - (total % 10)) % 10  #calculate check digit
    return check_digit

#Get UPC from user
while True:
    upc = input ("Enter a 12-digit UPC: ")
    if len(upc) == 12 and upc.isdigit():
        break

first11 = upc[:11]     #first 11 digitss
given_digit = int(upc[11])   #last digit

print("The first 11 digits are", first11)
print("The provided check digit is", given_digit)

print("Calculating...")

expected = find_UPC(first11)       #calculate expected check digit

print("The expected check digit is", expected)

#Compare and show result
if expected == given_digit:
    print("This is VALID UPC.")
else:
    print("This is an INVALID UPC.")