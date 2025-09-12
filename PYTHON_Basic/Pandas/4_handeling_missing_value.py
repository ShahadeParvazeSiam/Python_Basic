# # Handeling missing value 

# import pandas as pd 

# data = {
#     "Name":['siam', None , 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[20,None ,24,32,33,44,42,23],
#     "City":['tongi',None,'auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Performance_Score":[78,None,85,87,90,97,60,88],
#     "Salary":[20000,None,24000,32000,33000,44000,42000,23000]
# }

# df = pd.DataFrame(data)
# print(df)

# print(df.isnull()) # True means null 

# print(df.isnull().sum()) # .sum() means how many nulls 

#-----------------------------------------------------------------------------------

# # Drop 
# # if there is a row or column  that is totally null then sometime we need to drop that row or column
# # df.dropna(axis = 0 or 1 , inplace = True) 
# # here axis = 0 for droping row and axis = 1 for droping column

# import pandas as pd 

# data = {
#     "Name":['siam', None , 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[20,None ,24,32,33,44,42,23],
#     "City":['tongi',None,'auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Performance_Score":[78,None,85,87,90,97,60,88],
#     "Salary":[20000,None,24000,32000,33000,44000,42000,23000]
# }

# df = pd.DataFrame(data)
# print(df)

# df.dropna(axis=0, inplace=True) # if i put here axis = 1 then it will drop all column because every column has null value
# print(df)

# ------------------------------------------------------------------

# # we can fill the missing value with a random value ( for example : 0)
# # fillna(value, inplace=True)

# import pandas as pd 

# data = {
#     "Name":['siam', None , 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[20,None ,24,32,33,44,42,23],
#     "City":['tongi',None,'auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Performance_Score":[78,None,85,87,90,97,60,88],
#     "Salary":[20000,None,24000,32000,33000,44000,42000,23000]
# }

# df = pd.DataFrame(data)
# print(df)

# # df.fillna(0, inplace=True)
# # print(df)

# # We can also fill with mean, max or other aggregate functions

# df['Age'].fillna(df['Age'].mean(), inplace=True)
# df['Salary'].fillna(df['Salary'].max(), inplace=True)

# print(df)

# ---------------------------------
 
# # We can also fill the null value with approximate value by using :
# # .interpolate(method = "linear" or "polynomial" or many other )

# import pandas as pd 

# data = {
#     "Age":[20, 25, None, 35, 40 ],
    
# }
# df = pd.DataFrame(data)
# print(df)

# print('----------------------------------')

# df['Age'] = df['Age'].interpolate(method="linear")
# print(df)









