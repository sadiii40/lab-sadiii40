"""
Program Name: Lab6- User Login System  
Author: Sadikshya
Purpose: To check a username and password using a dictionary.
Date: 02/22/2026
"""

#Create dictionary with username and passwords
users = {
    "gwalters": "S3curePass!",
    "john": "Jp1234",
    "emma": "Emm@450",
    "guest": "guest"
}

#Ask for username
username = input("Enter username: ")

#Check if the username exists
if username not in users:
    print("User not found. Exiting.")
else:
    #Ask for password
    password = input("Enter password: ")

#Check if the password matches
if password == users [username]:
    if username == "guest":
        print (f"Welcome, {username}. You have Guest access.")
    else:
        print(f"Welcome, {username}. You have Security Level 1.")
else:
    print ("Access Denied")
