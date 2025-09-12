""" array[index] for 1d array , 
array[row,column] for 2d array"""

# import numpy as np 
# arr = np.array([10,20,30,40,50])

# print(arr[0])
# print(arr[1])

# print(arr[-1])
#------------------------------

# # Slicing 
# import numpy as np 
# arr = np.array([10,20,30,40,50,60,70,80])

# print(arr[1:5])
# print(arr[:5])
# print(arr[::2])
# print(arr[::-1]) # reverse the array

#--------------------------------------

# # Fancy indexing

# import numpy as np 
# arr = np.array([10,20,30,40,50,60,70,80])

# print(arr[[0,2,3,5]])

#-------------------------------

# # Filtering / boolean masking
# import numpy as np 
# arr = np.array([10,20,30,40,50,60,70,80])

# print(arr[arr> 30])
# print(arr[arr< 50])

# -------------------------------------

# # Reshape ( multi dimention to one dimention)
# # reshape (rows , columns)

# import numpy as np 
# arr = np.array([10,20,30,40,50,60])

# print (arr.reshape(3,2))

#---------------------------------------

"""multi dimention to one dimention : using .ravel() or .flatten()
.ravel() --> view
.flatten() --> copy"""

# import numpy as np 
# arr = np.array([[1,2,3], [4,5,6]])

# print(arr.ravel())
# print(arr.flatten())


