# Loops 
# while loop 
# count = 0
# while count < 5:
#     print(count)
#     count += 1
#-------------------
# count1 = 5
# while count1 > 0:
#     print(count1)
#     count1 -= 1
# else : 
#     print("while loop ended")
#-----------------
# For loop 
# language = 'python'
# for a in language :
#     print (a)
#------------------------
# range(start, stop, step)
# for i in range(0,20,3):
#     print(i)
# else : 
#     print("For loop ended")
#---------------------
#loop control statement
# 1.pass statement
# for i in range(0,20,3):
#     pass 
#-------------------
# 2. break statement
# for i in range(20):
#     if i==12:
#         break
#     print(i)
#---------------------
# 3. continue statement 
# for i in range(10):
#     if i==5:
#         continue # it just skip i = 5 
#     print(i)
#---------------------

# infinite loop game ( if i write "exit" then it stop)
# while True:
#     user_input = input("enter 'exit' to stop:")
#     if user_input == 'exit':
#         print("congrate! you exit")
#         break 
#     print("sorry try again")

# Nested loop 
# print numbers 1 to 3 for 3 times 
# for loop
# for i in range (3):
#     for number in range (1,4):
#         print(number)
#----------------------
# while loop
# i = 1

# while i < 4:
#     for number in range (1,4):
#         print(number)
    
#     i += 1
#-------------------
# find the prime number between 2 to 20
# for number in range (2,20):
#     for i in range (2,number):
#         if number % i == 0:
#             break
#     else :
#         print(number)
#-----------------------------
# Or 
# for number in range (2,10):
#     print("Checking:", number)
#     for i in range (2, number):
#         print(f"Dividing{number} by {i}")
#         if number % i == 0:
#             print (f"{number} is divisible by {i}, it is not prime")
#             break
#     else : 
#         print(f"{number} is prime")
#----------------------------------

# Assignment of loop 

# 1. print hello siam1 , hello siam2, hello siam3, hello siam4 in the same line 
# i = 1
# while i<4:
#     print(f"Hello siam{i}", end = " ")
#     i+=1

#-----------------------------

# 2. star pattern 

# 1. triangle 
# n=5
# for i in range (1,n+1):
#     for j in range(1,i+1):
#         print("*", end="")
#     print()

# or 
# n=5
# for i in range (1,n+1):
#     print("*" * i )
#------------------------------

# 2. reverse triangle
# n=5
# for i in range (n,0,-1):
#     for j in range(1,i+1):
#         print("*", end="")
#     print()
# or
# n = 5
# for i in range (n,0,-1):
#     print("*"*i)
#---------------------------

# Pyramid triangle 
# n=5
# for i in range (1,n+1):
#     print(" "*(n-i), end = " ")
#     print ("*" * (2*i - 1))
#---------------------------------

# Diamond shape 
# n=5
# for i in range (1,n+1):
#     print(" "*(n-i), end = " ")
#     print ("*" * (2*i - 1))

# for i in range (n-1,0,-1):
#     print(" "*(n-i), end = " ")
#     print ("*" * (2*i - 1))
#---------------------------------

# Factorial of a number exp: 5! = 5*4*3*2*1
# def factorial(n):
#     result = 1
#     while n > 0 : 
#         result = result * n
#         n-=1
#     return result
# print(factorial(5))
#----------------------------

# Find how many vowels are there in word ="Hi, i am siam. i love python"
# word ="Hi, i am siam. i love python"
# vowel = "aeiou"
# count = 0 

# for char in word:
#     if char.lower() in vowel:
#         count +=1
# print("number of vowels are: ", count)
#------------------------------------------

# find the longest word in a sentence 
# sentence ="Hi, i am siam. i love python, and i am comfortable in it"
# print (sentence.split())
# words = sentence.split()
# longest_word = ""

# for word in words: 
#     if len(word) > len (longest_word):
#         longest_word = word 

# print("The longest word is : ", longest_word)
#---------------------------------

# Fibonacci series : 0,1,1,2,3,5,8,13.......
# def fibo(n):
#     a,b = 0,1
#     count = 0 
#     while count < n :
#         print(a, end=" ")
#         a,b = b,a+b
#         count +=1
# fibo(10)




