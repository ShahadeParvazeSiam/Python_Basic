# print("Alhumdulillah")
# print ("I am siam")
# a = 5
# print(a)

# Variable 
# print (5+3)
# print("5+3")
# ---------------
# a='Siam'
# print("My name is ", a)
# print ("my name is",a, sep='__')
# ----------------
# siam = 10
# s = siam
# print(s)
# ----------------
# a=10
# print(a+2)
# ----------------
# a,b,c,d = 10,11,12,13
# print(a,b,c,d)
# ------------------
# Types of cases 
# MyName = "Siam" # pascal case 
# myName = "Siam" # camel case 
# myname = "Siam" # flat case 
# my_name = "Siam" # snake case 
# ------------------
# variable must start with letter or '_'   exp: a1, a2, _1, _2
# variables are case sensitive exp : myname and Myname is not same 

# Data type 
# 1. numeric 
# a1=1
# a2=2.5
# a3= complex(3,5)
# print(type(a1))
# print(type(a2))
# print(type(a3))
# ------------------------
# 2. sequence
# b1 = 'siam'
# b2 = [1,2,3,4,'siam'] # list
# b3 = (1,2,3,4,'siam') # tuple
# print(type(b1))
# print(type(b2))
# print(type(b3))
# -----------------------------
# 3. dictionary
# my_dic = {'name': 'siam', 'age':25, 'city':'Dhaka',}
# print(type(my_dic))
# ----------------------------------
# 4. set
# b2 = {1,2,3,4,'siam'} # set
# print(type(b2))
# -------------------------------------
# 5. boolean
# b1 = True
# b2 = False 
# print(type(b1),type(b2))
# -----------------------------------
# 6. binary
# a = b'siam'
# print(type(a))
#---------------------------------
#Another basic
# print('''you are a "good" person''')
# print("My name is Siam \n python is fun \n i love it")
#---------------------------------------
# Another basic 
# name='siam'
# age= 25
# city='Tongi'
# print("My name is", name, ",i am",age, "years old and i am from",city)
# print(f"My name is {name} , i am {age} years old and i am from {city}")
#------------------------------------------------
# Type casting
# string to int
# a= 10
# b= '15'
# print(a + int(b))
#-------------------
# int to string 
# a=10
# b=(str(a))
# print(type(b))
#-------------------
# all numerical can be string but all string can not be numerical
# float to int and int to float
# f1 = 22.2222
# f2 = int(f1)
# print (f2,type(f2))
#-----------------------
# implicit type casting
# a=10
# b=20.2222
# c=a+b
# print(c,type(c))
# another is explicit type casting

# INput function
# input function always reads input as string
# a= input('enter your name:')
# print (f"welcome {a}, lets change the world")
#-------------
# a= input()
# print (int(a)+int(a))
#---------------
# age = input('enter your age:')
# print(f"ohh next year you will be {int(age)+1}")
#--------------
# a=input('enter first number:')
# b=input('enter second number:')
# print(f"The sum of {a} and {b} is {int(a)+int(b)}")
#----------------------
# percentage of number 
# stu_name=input('Enter your name:')
# bangla = int(input('Enter your bangla number:'))
# english = int(input('Enter your english number:'))
# math = int(input('Enter your math number:'))
# print (f"Hi{stu_name}, your total number is{bangla+english+math}")
# percentage = (((bangla + english + math)/300)*100)
# print (f"The percentage of your number is {percentage}%")
#--------------------------
# Store data in dictionary
# user_data ={}
# user_data['name']=input('Enter your name:')
# user_data['age']=input('Enter your age:')
# user_data['city']=input('Enter your city:')
# user_data['blood_group']=input('Enter your blood group:')
# print(user_data)
#-----------------------------
#Operators
# 1. Arithmatic 
# a=5
# b=3
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)
#---------------------
# 2. Comparison (output will (True/False))
# a=5
# b=3
# print(a==b)
# print(a!=b)
# print(a>b)
# print(a<b)
#------------------------
# 3. Assignment 
# a=10
#---------------------
# 4. Logical
# a = 10
# b = 20
# print (a>10 and b>10)
# print (a==10 and b>10)
# print (a>10 or b>10)
# print (not(a==10 and b==20))
#--------------------------
# 5. Identity ( is , is not) it indicates the location of the memory
# a = [1,2,3]
# b = a
# c = [1,2,3]
# print (a is b) # b store a in same memory location
# print (a is c) # a and c store values in different location
# print (a is not b)
# --------------------
# 6. Membership ( in , not in )
# list = ['apple', 'mango', 'orange']
# print('apple' in list)
# print('banana' in list)
# print('apple' not in list)
#--------------------------
# 7. Bitwise and (&), or(|), not(~), xor(^) etc 
# a = 5
# b = 3
# c = 8
# print (a & b)
# print (a & c)
# print (a | b)
# print (a | c)

# Conditional statement ( if/else)
# 1. if / else
# temp = int(input("Enter current temp:"))
# if temp > 25:
#     print("It's a hot day")
# else:
#     print("It's a cool day")    
#------------------------------------
# marks = int(input("Enter your number:"))
# if marks >=80:
#     print("Your grade is : A+")
# elif marks >=70:
#     print("Your grade is : A")
# elif marks >=60:
#     print("Your grade is : B")
# elif marks >=50:
#     print("Your grade is : B-")
# elif marks >=40:
#     print("Your grade is : c")
# else:
#     print("Sorry! You are fail")
#---------------------------
# Nested if/else
# number = int(input("Enter number:"))
# if number>0:
#     if number % 2 == 0: 
#         print("The number is even.")
#     else : 
#         print("The number is odd.")
# else :
#     if number == 0: 
#         print("The number is zero.")
#     elif number % -2 == 0: 
#         print("The number is negative even.")
#     else:
#         print("The number is negative odd.")
#-----------------------------------
# Conditional expression
# age = int(input("Enter number:"))
# status = "Adult" if age >= 18 else "Kid"
# print(status)
#--------------------------------------
# age = int(input("Enter number:"))
# status = "Adult" if age >= 18 else "Teen" if age >=12 else "Kid"
# print(status)

#-----------------------------------------
# If a year is leap year?
# Condition : i) 4 divisible and 100 not divisible    ii) 400 divisible
# year = int(input('Enter a year:'))
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0) :
#     print(f"{year} is a leap year")
# else :
#     print (f"{year} is not a leap year")

#-------------------------------------------------
# username and password authantication
# real_username = "SIAM"
# real_password = "siam123"

# username = input('Enter your username: ')
# password = input('Enter your password: ')

# if username == real_username : 
#     if password == real_password :
#         print ('Welcome! Login is successfully done.')
#     else : 
#         print("Incorrect password")
# else : 
#     print ("Invalid username.")

#----------------------------------------------------
# Check college admission eligibility . Conditions are : 
# i) math marks >= 65 and physics marks >= 55 and chemistry marks >= 50 and sum of three subject marks >= 180 
# ii) or math + physics >= 140 
# print ('College admission eligibility checking')
# math_marks = int(input("Enter your math marks: "))
# physics_marks = int(input("Enter your physics marks: "))
# chemistry_marks = int(input("Enter your chemistry marks: "))

# if (math_marks >= 65 and
#     physics_marks >= 55 and
#     chemistry_marks >= 50 and
#     (math_marks + physics_marks + chemistry_marks) >= 180) or (math_marks + physics_marks) >= 140 :
#     print('You are eligible!')
# else : 
#     print('You are not eligible!')

#-------------------------------------------------------------
# Function
# def greeting():
#     print("Welcome to my python course")
# greeting()
#----------------------------------------------------
# def sum(a,b):  # parameters are a,b
#     result = a + b
#     print (result)
# sum(5,3) # arguments are 5,3
# #or
# sum(a=100, b=200)
# #or
# sum(b=100, a=200)
#------------------------------------ 
#with return 
# def add(a,b):
#     sum = a+b
#     return sum 
# temp =add(10,20)
# print(temp)
# print(type(temp))
# without return statement python show the data type 'NoneType'
#--------------------------------------------
# pass statement 
# def kichuna():
#     pass 
# print('hello siam')
# # its just pass the function and do nothing



