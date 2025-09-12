# Insert elements in a array 

# np.insert(array, index, value, asix )
# if , axis = 0 (row wise)
#     axis = 1 (column wise)

# import numpy as np
# arr = np.array([10,20,30,40,50,60,70])
# print(arr)

# new_arr = np.insert(arr, 2, 100, axis=0)
# print(new_arr)

#--------------------------------

# Insert in 2D array

# import numpy as np
# arr = np.array([[1,2], [3,4],[5,6]])
# print(arr)

# new_arr = np.insert(arr, 2, [7,8], axis=0) #axis = 0 (rowwise)
# print(new_arr)

# new_arr1 = np.insert(arr, 2, [7,8,9], axis=1) # axis = 1 (column wise)
# print(new_arr1)

# new_arr2 = np.insert(arr, 2, [7,8], axis=None) # axis = none ( flatten array)
# print(new_arr2)
#------------------------------

# # Append in array
# import numpy as np
# arr = np.array([10,20,30,40])
# print(arr)

# new_arr = np.append(arr, [50,60,70])
# print(new_arr)

#-------------------------

# Concatenate arrays 

# import numpy as np
# arr1 = np.array([10,20,30])
# arr2 = np.array([40,50,60])
# new_arr = np.concatenate((arr1,arr2), axis=0)
# print(new_arr)

#------------------------

# Delete from array
# np.delete(array, index, axis=0) for flatten array

# import numpy as np
# arr = np.array([10,20,30,40,50,60])

# new_arr = np.delete(arr, 2)
# print(new_arr)

# # Delete from 2d array
# import numpy as np
# arr = np.array([[10,20,30],[40,50,60],[70,30,20]])
# print(arr)

# new_arr = np.delete(arr, 0, axis=0)
# print(new_arr)

# """"In 3D array :
# axis=0 → পুরো ব্লক কেটে দেবে

# axis=1 → row কেটে দেবে (তোমার দরকার)

# axis=2 → column কেটে দেবে"""

# # one[] --> 1D
# # Two[[]] --> 2D
# # Three[[[]]] ---> 3D

#--------------------------------------

# # Stacking 

# # vertically --> vstack() --> row wise 
# # horizontally --> hstack() --> column wise 

# import numpy as np 

# arr1 = np.array([1,2,3])
# arr2 = np.array([2,4,5])
# arr3 = np.array([7,8,9])

# print(np.vstack(((arr1, arr2, arr3))))
# print(np.hstack(((arr1, arr2, arr3))))

#--------------------------------------

# # Split 

# """ np.split() ---> equally split
# np.hsplit()
# np.vsplit()"""

# import numpy as np 
# arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])

# print(np.split(arr, 3))

# ----------------------------------

# Broadcasting ( The alternative of loop)

# # 10 % discount in price 
# import numpy as np

# price = np.array([100, 200, 300])
# discount = 10

# final_price = price -(price*discount/100)

# print(final_price)

#-----------------------------

# import numpy as np

# price = np.array([100, 200, 300])

# new_price = price + 10
# print(new_price)

# new_price1 = price + [10, 20, 30]
# print(new_price1)

# new_price2 = price * 2
# print(new_price2)



# # """new_price3 = price + [10,20]
# # print(new_price3)""" # This will show error 

#-------------------------

# # 2D + 1D

# import numpy as np

# arr = np.array([[100, 200, 300], [400, 500, 600]])
# arr1 = np.array([10, 20, 30])

# result = arr + arr1

# print(result)






