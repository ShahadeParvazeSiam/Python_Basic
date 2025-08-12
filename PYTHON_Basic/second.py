# Function Argument 
# There are 4 types of functions arguments 

# 1. Required argument 

# def greeting (name) :
#     print ("Hello",name,'!','How are you?')
# greeting ('Siam')
#--------------------------
# def course (course_name, name):
#     print("Welcome to the",course_name,'course by', name)
# course('python','siam')
#-------------------------------
# 2. Default argument 

# def user(name='siam'):
#     print ("Hello",name)
# user()
# user('Rishav')
#---------------------------
# 3. Keyword argument

# def number (a,b):
#     return a + b
# result = number (b=10 , a=20) # with keyword argument
# print (result)
# result = number (10,20) # positional argument
# print(result)
#----------------------------
# 4. Arbitrary positional argument (i)
# def numbers(*number):
#     return sum(number)
# op = numbers(1,2,3,4,5)
# print(op)
#----------------------
# def greeting (*names):
#     for user_name in names:
#         print("Hello",user_name)
# greeting('shahade','parvaze', 'siam')
#----------------------------
# 4. Arbitrary keyword argument (ii)
# def details(**user):
#     for key,value in user.items():
#         print(f"{key}:{value}")
# details (name='siam', age=25, city='tongi', weight='75kg')

#----------------------------------------
# String 
# print ("Hello world")
# print (''' "Hello world" ''')
# print (" \" Hello World \" ")
#---------------------
# 1. Old style % 
# name = 'siam'
# age = 25
# print("My name is %s and i am %d years old" %(name, age))
#--------------------------
# 2. str.format()
# name = 'siam'
# age = 25
# print("My name is {} and i am {} years old" .format(name, age))
# print("My name is {1} and i am {0} years old" .format(name, age)) # 0,1 are index number 
# print("My name is {name} and i am {age} years old" .format(name='siam', age=25))
# print("My name is {name} and i am {age} years old" .format(name=name, age=age))
#-------------------------------
# 3. f string
# name = 'siam'
# age = 25 
# print(f"My name is {name} and i am {age} years old ")
# print(f"My name is {name} and i am {age} years old , \n Ingshallah in 5 years i will be {age+5} years old ")
#---------------------
# Others
# print("hello\nworld")
# print("hello\tworld") # tab
#---------------------------
# a = 'hello'
# b = 'world'
# print(a+b)
# print(a*2)
# print(a[1]) # output: e
# print(a[0],b[0],b[1]) # output: h w o
# print(a[1:4]) #output: ell
# #-------------------------
# if 'h' in a:
#     print('yes')
# else:
#     print('no')

# if 'h' not in a:
#     print('yes')
# else:
#     print('no')
# #-----------------------
# print(r"hello\nworld") # raw string
#--------------------------
# String indexing
# name = 's   i  a  m'
#         0   1  2  3  ( positive index)
#         -4 -3 -2 -1  ( negative index)
#-------------------------
# name = 'siam'
# print(name[-1]) #print the last char
# print(name[-3]) #print the third last char
#---------------------------
# String slicing : string[start : end : step]
# name= 'bangladesh'
# print (name [0:9:2])
# print (name [0:3])
# print (name[0::2]) #print every second char
# print (name[:]) # all char
# print (name[::]) # all char
# #reverse the string
# print (name[::-1])
#-------------------------
# string methods 
# word = 'hello world'
# print(len(word))
# print(word.upper())
# print(word.lower())
# print(word.count('l')) # how many times 'l' in the string
# print(word.find('h'))  # find the index of the char in the string
# print(word.split())
# print(word.replace("hello","hi"))
# print(word.replace("world","siam"))
# # strip()
# word2 ='     siam     '
# print(word2.strip())
# #join
# word3 = ('my', 'name', 'is', 'siam')
# print(" ".join(word3))
# print(", ".join(word3))
# print("_ ".join(word3))
# print(" - ".join(word3))
#---------------------------------------
# String Assignment
# Q.1: print the value of pi=3.141592656559 like 3.14 using .format and f string
# pi=3.141592656559
# print ("{:.2f}".format(pi)) #using .format
# print(f"{pi:.2f}") # using f string
#-----------------------------------------
# Q.2: suppose word="i love python". print index 2 to 8 and step is 2 
# word="i love python" 
# print(word [2:8:2])
#------------------------
# Q.3: slice to get the middle of the string word='python' and word1='pytnoon'
# word='python'  
# word1='pytnoon'

# def mid_str(string):
#     middle = int(len(string)/2)
#     if len(string) % 2 ==0:
#         return string[middle-1 : middle+1]
#     else :
#         return string[middle]
# print (mid_str(word))
# print (mid_str(word1))
#--------------------------------------
# Q.4: Remove the first 3 and the last 3 char of word = "i love python"
# word = "i love python"
# print(word[3:-3])
#--------------------------
# Q.5: print the last 4 char of word = "clasification" 
# word = "clasification" 
# print(word[-4:])
#-----------------------------
# Q.6: reverse word = "python "
# word = "python"
# print(word[::-1])
#-----------------------------------
# Q.7: word = "madam", word1 = "apple" are those strings palindrome or not 
# word = "madam"
# word1 = "apple"

# def palindrome(string): 
#     if string[::-1] == string: 
#         print(f"Yes, {string} is palindrome!")
#     else:
#         print(f"No, {string} is not palindrome!")
# palindrome(word)
# palindrome(word1)











    


