# Missing value handeling 

# # using np.isnan(array)

# import numpy as np

# arr = np.array([1,2,3,np.nan,5,6,7,np.nan])

# print(np.isnan(arr)) # where output is true thats mean its a null value

# # to replace the null value with a specific value

# new_arr = np.nan_to_num(arr, nan=100)

# print(new_arr)

#----------------------------------

# if there are infinite values in a array 

import numpy as np

arr = np.array([1,2,3,np.inf,5,6,7,-np.inf])

print(np.isinf(arr))

# # to replace the positive or negative infinite value with a specific value

new_arr = np.nan_to_num(arr, posinf=1000, neginf=-1000)

print(new_arr)

