# File handeling

# mode 'r' read , 'w' write, 'a' append

# File open and read
# file = open('D:\PYTHON\File_handeling\example.txt', 'r')
# content = file.read()
# print(content)
# file.close() # best practice 
#----------------------
# Only read the firstline 
# file = open('D:\PYTHON\File_handeling\example.txt', 'r')
# content = file.readline()
# print(content)
# file.close()
#---------------
# Read the content in a list 
# file = open('D:\PYTHON\File_handeling\example.txt', 'r')
# content = file.readlines()
# print(content)
# file.close()

#---------------------------

# Write 
# file = open('example2.txt', 'w')
# file.write("Assalamualaikum")
# file.close()
# #-----------
# file = open('example2.txt', 'w')
# file.write("Assalamualaikum, sir") # it just overwrite the content and to avoid this we use appand "a"
# file.close()

#---------------------
# Append
# file = open('example2.txt', 'a')
# file.write("\n How are you? \n i am fine ")
# file.close()

#------------------
# Another method to close file "with" statement

# with open('example2.txt', 'r') as file:
#     content = file.read()
#     print(content)


# if the file is in same folder then we have to use full path like "example.txt"
# if the file is in another place like "example2.txt" then we can use full path or only name 

# You can also open, read , write, close the  pdf file, csv file, excel file and others 


