# List
# Mixed data type list : mixed = [1, "siam", 3.141, True ]
# Nested list: nested = [1,2,[2,3],[1,2,3]]
# ------------------
# Access list elements 
# list = [10, 20, 30, 40, 50]
# print(list[0], list[1])
# # for last and second last elements : 
# print(list[-1], list[-2])
#-----------------------------------

# List slicing:
# list_name [start : stop : step]
# list = [10, 20, 30, 40, 50, 60, 70]
# #index : 0, 1,  ,2, 3,  4,  5,  6
# #neg.idx:-7,-6,-5, -4, -3, -2, -1
# # slice from index 1 to 3
# print(list[1:4])
# # start to index 3
# print(list[:4])
# # print alternative elements
# print(list[::2])
# # reverse the list 
# print(list[::-1])
# # Last three elements : 
# print (list[-3:])
#----------------------------------

# Modifying list 
# fruits =['apple', 'banana', 'cherry']

# # changing elements
# fruits[1] = 'blueberry'
# print(fruits)

# # add elements 
# fruits.append('mango')
# print(fruits)

# # remove elements 
# fruits.remove('mango')
# print(fruits)

# # extend elements 
# more_fruits = ['banana', 'date']
# fruits.extend(more_fruits)
# print(fruits)

# # insert 
# fruits.insert(0, 'orange')
# print(fruits)

# # clear ( make list empty)
# fruits.clear()
# print(fruits)

# # find index number 
# fruits =['apple', 'banana', 'cherry', 'apple']
# # index = fruits.index('apple')
# # print(index)
# index1 = fruits.index('apple', 2) # find index number after 2 
# print(index1)

# # count elements 
# fruits =['apple', 'banana', 'cherry', 'apple']
# count = fruits.count('apple')
# print(count)

# # reverse list 
# fruits =['banana', 'cherry', 'apple']
# fruits.reverse()
# print(fruits)

# # sort 
# list = [30, 40, 10, 20, 60, 40]
# list.sort()  # asc
# print(list)
# list.sort(reverse=True)
# print(list)

# # sort based on length
# fruits =['apple', 'banana', 'cherry', 'apple', 'blueberry']
# fruits.sort(key=len)
# print(fruits)
# fruits.sort(key=len, reverse=True)
# print(fruits)

# # pop with index value 
# list = [10, 20, 30, 40]
# poped = list.pop(2)
# print(poped)
# print(list)

# last = list.pop() # it pop default last value
# print(last)
# print(list)

# # copy
# fruits =['apple', 'banana', 'cherry', 'apple', 'blueberry']
# copy_fru = fruits.copy()
# print(copy_fru)
# copy_fru.append('mango')   # modifying the copy does not effect the original list
# print(copy_fru)
# print(fruits)
#-----------------------------------

# Join

# # using + 
# list1 = [1, 2, 3, 4]
# list2 = ['a', 'b', 'c']
# list3 = list1 + list2
# print (list3)

# # using append ( for loop )
# for x in list2:
#     list1.append(x)
# print(list1)

# # using extend 
# list1 = [1, 2, 3, 4]
# list2 = ['a', 'b', 'c']
# list1.extend(list2)
# print(list1)
#---------------------------------------------------

# list comprehensions
# syntex: 
# new_list = [expression 'for' item 'in' iteration 'if' condition]

# # create a list of square from 1 to 5
# square = [x**2 for x in range (1,6)]
# print (square)

# # create a list of even numbers from 0 to 20
# even = [x for x in range(0,21) if x % 2 == 0]
# print(even)
# # or 
# even1 = [x for x in range(0,21,2)]
# print(even)

# # make list upper and lower case 
# fruits =['Apple', 'BANANA', 'cherry', 'Apple', 'blueberry']
# print (fruits)

# upper_fruits = [x.upper() for x in fruits]
# print(upper_fruits)

# lower_fruits = [y.lower() for y in fruits]
# print(lower_fruits)

#------------------------
# # flatten a nested list
# nested_list = [[1,2], [3,4], [5,6]]
# flatten_list = [item for sublist in nested_list for item in sublist]
# print(flatten_list)

# # or 

# def flatten_list(x): 
#     return [item for sublist in x for item in sublist]
# final_list = flatten_list(nested_list)
# print(final_list)

#-------------------------------------

# # list iteration
# fruits =['Apple', 'BANANA', 'cherry', 'Apple', 'blueberry']
# for x in fruits:
#     print(x)

# print ("------------------------")
# # While loop 
# y = 0
# while y < len(fruits):
#     print(fruits[y])
#     y += 1



# ---------------------------------------

# TUPLES 
# it is unchangable ( we can not add, remove, extend etc. like list)
# a = 1, 2, 3, 4, 5  ( this is also a tuple)
# Tuple is 90% like list 

# # tuple constructor 
# list = [1,2,3,4]
# now_tuple = tuple(list)
# print(now_tuple)
#------------------------
# a = ('a') # it is not tuple , it is string
# b = (1) # it is not tuple , it is int

# a1 = ('a',) # it is tuple 
# b1 = ( 1,)  # it is tuple
#----------------------------
# # Concatenation
# tuple1 = (1,2,3,4)
# tuple2 = (5,6,7,8)
# tuple3 = tuple1 + tuple2 
# print (tuple3)
#---------------------------
# # Repetation 
# tuple = ('hello', 'hello') * 3
# print(tuple)
#---------------------------
# # Checking item 
# number = (1,2,3,4,5)
# print (3 in number)
# ---------------------------

# in tuple for loop and while loop as like as list

# Tuple have only two methods because it is not changeable 
# # 1. count 
# num = (1,2,2,2,2,3,4,5)
# print (num.count(2))

# # 2. index
# num = (1,2,2,2,2,3,4,5)
# print (num.index(5))

#---------------------------
# # tuple functions 
# number = (1,2,3,4,5)
# print(len(number))

# sort_num = sorted(number) # after sorting the tuple turned into a list
# # now make the list tuple
# sort_num1 = tuple(sort_num)
# print(sort_num1)   

# print (sum(number))

# print (min(number))

# print (max(number))
#--------------------------
# # Packing and unpacking tuple
# #packing
# a = 1
# b = 'siam'
# c = 3.32
# d = a,b,c
# print (d)

# # unpacking
# a,b,c = d 
# print(a)
# print(b)
# print(c)

#-----------------------
# # Q. in this tuple_number = (1,2,3,4,5) at the 0 index replace 1 by 100 
# # first make the tuple to list , then perform modification , then make the list again tuple 
# tuple_number = (1,2,3,4,5)
# list_number = list(tuple_number)
# list_number[0] = 100
# tuple_number = tuple(list_number)
# print(tuple_number)
#-------------------------------

# Q. a = [201, 223, 546, 765, 790] this is a list. reverse each item in the list like output : a=[102,322.......]
# a = [201, 223, 546, 765, 790]
# reversed_list = [int(str(num)[::-1]) for num in a] # first we make it string then reverse and then make it int 

# print(reversed_list)


#--------------------------------------------------


# Set 
# set is a collection of "unique" items ( it do not allow duplicate items)
# it can not be index because it is unordered
# full set is mutable (you can add or remove ) but the elements of set is immutable (can not replace)
#---------------------------------
# set operation
# fruits ={'Apple', 'BANANA', 'cherry', 'blueberry'}
# fruits.add('Date')
# print(fruits)

# # fruits.remove('orange')
# # print(fruits)

# fruits.discard('orange')  # same as remove but it will not give you error if the item is not in set but .remove give error 
# print(fruits)
#-------------------------------

# Set methods 

# # 1. Union
# a={1,2,3}
# b={3,4,5}
# union_set = a.union(b)
# print(union_set)
# #or
# union_set1= a | b
# print(union_set1)


# # intersection
# a={1,2,3}
# b={3,4,5}
# inter_set = a.intersection(b)
# print(inter_set)
# # or
# inter_set1 = a & b
# print(inter_set1)


# Difference ( elements present in first set only)
# a={1,2,3}
# b={3,4,5}
# diff_set = a.difference(b)
# print(diff_set)
# # or
# diff_set1 = a - b
# print(diff_set1)

# symmetric difference ( output: which elements are not commom)
# a={1,2,3}
# b={3,4,5}
# sym_set = a.symmetric_difference(b)
# print(sym_set)
# #or 
# sym_set1 = a ^ b
# print(sym_set1)

#-----------------------------

# set iteration

# for loop
# a = {1,2,3,4,5}
# for i in a:
#     print(i)

# while loop does not support because while loop need the index number 
# To perform while loop first convert the set into list 

# set comprehension
# cube_num = {x**3 for x in range (1,6)}
# print(cube_num)



#-------------------------------------------------------------------------------------------------


# Dictionary

# key value pair
# ordered
# changeable
# do not allow duplicate
# key ( unique, immutable)
# value (any data type , no need to be unique)
# emply_dic = {}
#--------------------------

# create dictionary

# # 1. 
# my_dict = {"name": "siam", "age": 25, "city": "tongi"}
# print(my_dict)

# # 2. 
# my_dict1 = dict(name="siam", age=25, city= "tongi")
# print(my_dict1)

# # 3. using tuple 
# my_dict2 = dict([('name', 'siam'), ('age', 25), ('city', 'tongi')])
# print(my_dict2)
#---------------------------------------

# # Access dictionary
# my_dict = {"name": "siam", "age": 25, "city": "tongi", "grade": "A+"}
# print(my_dict["city"])
# # keys
# print(my_dict.keys())
# # values
# print(my_dict.values())
# # items 
# print(my_dict.items())
# # get
# print(my_dict.get("name"))
# print(my_dict.get("email", 'NAI'))

# # add item
# my_dict["email"] = "siam@gmail.com"
# print(my_dict)

# # modify item
# my_dict["grade"] = "A-"
# print(my_dict)

# # remove item
# del my_dict["grade"]
# print(my_dict)

# # pop
# poped = my_dict.pop("age")
# print(poped)
# print(my_dict)
#----------------------------------------------

# Iteration
# my_dict = {"name": "siam", "age": 25, "city": "tongi", "grade": "A+"}

# # loop through keys
# for i in my_dict:
#     print(i)

# print("-----------------")

# # loop through values 
# for j in my_dict:
#     print(my_dict[j])
# # or 
# for j in my_dict.values():
#     print(j)

# print("-----------------")

# # loop through keys and values 
# for a,b in my_dict.items():
#     print(a,b)

#-----------------------------------------------

# Nested dictionary

# student = {
#     "student1" : {"name": "siam", "age": 25, "city": "tongi", "grade": "A+"},
#     "student2" : {"name": "shahed", "age": 26, "city": "dhaka", "grade": "A-"}
# }
# print(student)

# print (student["student1"])
# print (student["student2"])

# print (student["student1"]["city"])
# print (student["student2"]["name"])
#------------------------------------------

# Dictionary comprehension
# square = {x: x*x for x in range(1,6)}
# print(square) 

#---------------------------------------------

# Lamda function
# add = lambda x,y:x+y
# print(add(3,5))

# sub = lambda x,y:x-y
# print(sub(8,5))








