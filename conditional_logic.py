# if statement is a conditional statement that runs a block of code if a specified condition is true
# if else statement is a conditional statement that runs a block of code if a specified conditional is true and another block of code if the condition is false
# elif statement is a conditional statement that runs a block of code if a specified condition is true

# if_statement = True
# if if_statement:
    # print("if statement is true")
# else:
    # print("if statement is false")

# passmark = 30
# totalmark = 60
# student_score = int(input("enter your score: "))
# if student_score >= passmark and student_score <= totalmark:
#     print("you have passed")
# else:
#     print("you have failed")

    # classwork
    # create a program that will check if a user is eligbile to vote
    # the program should ask the user to enter their name and age 

# votingAge = 18
# name = input ("enter your name: ")
# int(input("enter your age: "))
# if age >= votingAge:
#     print(f"{name} is {age}, you are eligible to vote.")
# else:
#     print(f"{name} is {age}, you are not eligible to vote.")     

# ass
# write a program that check if level of temp and humidity is high or low, ask user for both value and print the state of the weather if its cold, hot and humidy

# temperature = int(input("enter the temperature: "))
# humidity = int(input("enter the humdity: "))
# if temperature >= 20 and humidity >= 40:
#     print(f"the weather is hot and humdiy ")
# elif temperature >= 20 and humidity < 40:
#     print(f"the weather is hot and humidy") 
# elif temperature < 20 and humidity >= 40:
#     print(f"the weather is cold and humidy")
# else:
#     print(f"the weather is cold and humdiy")       

#  print("temperature:", temperature , "humditiy:", humidity, "% ->", "the weather is hot and humidy")

#  nested if statement/conditional statement
#  nested conditions occur when one if / elif / else statement is placed inside an if / elif / else block. this allows fir miore grandular / complex decision making process,
#  where a secondary condition depends on the outcome of a primary decision. 

# example: a movie theater might have different ticket prices based on age and then further conditions are needed

# age = int(input('enter your age'))
# day = input("enter the day (weekdays/weekend)").lower()

# ticket_price = 0

# if age <12:
#     if day == 'weekday':
#         ticket_price = 1000
#     elif day == 'weekend':
#         ticket_price = 1500
#     else:
#         print("invalid day entered")    
# elif age >= 12 and age < 65:
#     if day == 'weekday':
#         ticket_price = 2000
#     elif day == "weekend":
#         ticket_price = 2500
#     else:
#         print("invlid day entered")
# elif age >= 65 and age < 120:
#     if day == 'weekday':  
#         ticket_price = 3000
#     elif day == "weekend":
#         ticket_price = 3500     
# else:
#     print('invalid age')   

# if ticket_price > 0:
#     print(f"your ticket price is: #{ticket_price}")   
   
# classwork
# create a python program that prompts the user to enter a numerical score (0-100) and then displays the corresponding letters grade (A,B,C,D,F) based on the predefined grading scale:
# 90 - 100: A
# 80 - 89: B
# 7O - 79: C
# 60 - 69: D
# 0 - 59: F

# score = int(input("enter your score (0-100):"))

# if score >= 90:
#     print("grade A")
# elif score >= 80: 
#     print("grade B")
# elif score >= 70:
#     print("grade C")
# elif score >= 60:
#     print("grade D")
# elif score >= 0:
#     print("grade F")
# else:
#     print(f"your grade is:{grade}")
    

# ass nested if statement
# create a program that will check if a user is eligible to vote and if they are eligible, check if they are registered to vote
# the program should ask the user to enter their name,age and if they are registered to vote (yes/no)  
# print a message that will tell the user if they are eligible to vote or not their name,age and registration status

# name = input("enter your name:")
# age = int(input("enter your age:"))
# reg = input("are you registered to vote? (yes/no):")

# if age >= 18: reg == "yes":
#     print(name, "you are", age, "and eligible to vote.")
# elif age >=:18 reg == "no":
#         print(name, "you are", age, "but not eligible to registered to vote.")
# else:
#     print(name, "you are", age, "and not eligible to vote yet.")
        