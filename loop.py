# loops are fundamental control structures that allows a block of code to be executed repeatedly. this is essential for automating repetitive tasks, processing collectors of data and
# peforming operations until a certain condition is met.
# types of loops in python
# for loop
# while loop
# the break and continue statement
# syntax
# for item in sequence:
# the for loop is used for iterating over sequence (such as a list, tuple, strings and range) or other iterable objects.
# looping over a list
fruits = {'apple', 'banana', 'cherry'}

# for fruits in fruits: 
#     print(f'i like {fruits}')

# # looping over a string
# word = "python"
# for char in word:
#     print(char)

# the range() function
# the range functionis often used with loops to generate a sequence of numbers. its is very memory efficient way to create numerical sequences

# for i in range(10):
    # print(i)    ""empty string

# for j in range(1,10,4):
#     print(j)
# the while loop
# the while loop repeatedly executes a block of code as long as a specificied remains True. it is used to when you don't know in advance how many times the loop needs to run, but rather needs to continue based on a condition
# While conditon:

# example: simple countdown
countdown = 20

# while countdown > 0:
#     print(countdown)
#     countdown -= 1
# print("explode !")    
  
# example: user input validation
# password = ""

# while password != "dapoe":
#     password = input("enter the password: ")
#     if password != "dapoe":
#         print("incorrect password, try again")
# print("access granted")       

# classwork
# write a program that will ask a user to enter a number and print all the even numbers from 1 to that number using for loop and while loop.

# user_number =int(input("enter number: "))
# print('even numbers using for loop')

# for i in range(1, user_number + 1):
#     print(i, end = ' ')

# print('\neven numbers using while loop')

# i = 2
# while i <= user_number:
#     print(i, end= ' ,')
#     i += 2

# nested loops:
# it is just like conditional statements, loops can also be nested. it occurs when one loop is placed inside another loop. the inner loop complete all its iterations for each single iteractions for each single iteration of the outer loop

# example: multiplication table
# print('multiplication table (1-3):')

# for i in range (1,6): #outer loop
#     for j in range (1,5): # inner loop for columns 
#         print(f"{i}+{j}= {i+j}\t", end= " " ) #\t tab spacing
#     print() #newline after each row the inner loop    
 
# for i in range (1, 10):
#     for j in range (i):
#         print ("*", end = " ")
#         print()

# # example: loop through an item

# for i in range (1,5): 
#     for x in range (1,5):
#         print(f"{i} and {x}\t", end='')
#     print()      

# contolling loops": it provides special statement (break and continue) it gives you more control over how loops behaves during execution, it is used when an exist condition is met inside the loop, and there's no need to continue with any further iteration.
# example: skipping even numbers
# for i in range (1,20):




# for num in numbers:
#     total += num #add each number total
# print(f" sum: {total}")      



# atm pin verification  


# my_pin = "2345"
# attempts = 0

# while True:
#     pin = input("enter your 4 digit pin: ")
#     attempts += 1

    # if pin == my_pin:
        # print('access granted')
#         break
#     else:
#         print('wrong pin')
#         print (attempts)

#     if attempts == 3:
#         print('card blocked after 3 attempts')    
#         break

user_pin = "1234"
account_balance = 50,000

attempts = 3
while attempts > 0:
    user_pin = input("enter your 4 digit pin: ")
    if user_pin == user_pin:
        print('acess granted welcome')
while True:
    print("1. check balance ")
    print("2. deposit money ")
    print("3. withdraw money ")
    print("4. exit ")
    
#     choice = input(" enter your choice (1 - 4): ")
# if choice == "1"
#     print("your balance is:", balance)






    