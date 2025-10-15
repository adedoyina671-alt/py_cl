# What is variables: variables are container that holds the value e.g age_variable = value, it is use to store different kind of information

# variable_name = Value
# variable_name = value (camel cassing)
# variable_name_house = value (snake naming)

# 1st_name = value # invalid
# first-name = value # invalid 

# firstname = Value
# firstNmae = value 

# first_name = "tope"

# Data types in python 
# int which hold whole number e.g 5, 10, -20
# float which hold decimal number e.g 5.6, 10.2, -20
# bool which hold true or false e.g True, False
# str which holds strings "tola" "5525" "True" 

# int wifi_password = 5;
# wifi_password = 1111111
# To check the types of variable you name we use "type conversation" and to convert from one variable to another, any input from a user python will always read a string

firstName = "dapoe"
age = 20
height = 5.6
is_student = True

print (type(firstName))
print (type(age))
print (type(height))
print (type(is_student))

# getting user input 
# input () function is use to get input from a user name: and it is always seen as strings even if the user types a number 5, 10, 20.
# this is where the type conservation becomes essential.

# the Syntax/ or how it been called

# user_password = input("Enter your password") 
# print("your password is :" + user_password)

# username = input("Enter your username; ")
# user_password = input("Enter your pasword: ")

# print("your username is :" + username)
# print("your password is :" + user_password)

# name = "dapoe"

# print("welcome: " + name + " home")

# type conversion 
# int(value) this convert the value to an interger 
# float(value) this convert the value to a float
# str(value) this convert the value to a string  

# strings to interger 
actual_value = "10"
new_conversion = str(actual_value) #the syntax for to convert from strings to int
# print(f"the actual_value is {actual_value} is and of type {type(actual_value)}")
# print(f"the new_conversion is {new_conversion} and is of types {type(new_conversion)}")
# "f" it is a way to format string in python

# ass
# create two input for a user and convert them to integer