# NumPy ( Numerical Python and it working with array)

# # 1D array
# import numpy as np
# num_array = np.array([1,2,3,4,5])
# print(num_array)

# # 2D array
# import numpy as np
# num1_array = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(num1_array)

# # Zeros array (Shape)
# import numpy as np
# zero_array = np.zeros((3,4))
# print(zero_array)

# # Ones array (Shape)
# import numpy as np
# one_array = np.ones((3,4))
# print(one_array)

# # Full Array (Shape, value)
# import numpy as np
# full_array = np.full((3,4), 7)
# print(full_array)
#-------------------------------------

# Creating a sequence of number using arange(start, stop, step)
# import numpy as np
# arr = np.arange(0,10,2)
# print(arr)

# # Identity matrix 
# import numpy as np
# identity = np.eye(4)
# print(identity)

# -------------------------------- 

# # shape 
# import numpy as np 
# arr_2d = np.array([[1,2,3], [1,5,6],[10,12,11]])
# print(arr_2d.shape)

# # Size 
# print(arr_2d.size)
#-------------------------------

# Number of dimention
# import numpy as np 
# arr_1 = np.array([1,2,3])
# arr_2 = np.array([[1,2,3], [1,5,6]])
# arr_3 = np.array([[[1,2,3], [1,5,6],[10,12,11]]])
# print(arr_1.ndim)
# print(arr_2.ndim)
# print(arr_3.ndim)
#-----------------------------

# # Data type 
# import numpy as np 
# arr = np.array([1.5,2,3.6])
# print(arr.dtype)

# # Change data type 
# int_arr = arr.astype(int)
# print(int_arr)

#-----------------------------

# # Maths inside array
# import numpy as np 
# arr = np.array([10,20,30])

# print(arr + 5)
# print(arr * 5)
# print(arr ** 2)

#-----------------------------

# # Aggrigate function
# import numpy as np 
# arr = np.array([10,20,30,40,50,60,70])

# print(np.sum(arr))
# print(np.mean(arr))
# print(np.min(arr))
# print(np.max(arr))
# print(np.std(arr)) # standard daviation
# print(np.var(arr)) # variance


