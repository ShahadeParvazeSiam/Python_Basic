# # To display first and last 10 rows 
# import pandas as pd 

# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# # print(df.head(10))
# # print(df.tail(10))

# # Display info 
# print(df.info())

#--------------------------------------------------------------------

# # Discribe()

# import pandas as pd 

# data = {
#     "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[20,22,24,32,33,44,42,23],
#     "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Salary":[20000,22000,24000,32000,33000,44000,42000,23000],
# }

# df = pd.DataFrame(data)

# print("Simple Dataframe")
# print(df)

# print("Discriptive statistics")
# print(df.describe())

# """ STD means standard deviation

# [10,11,12,13,14] ---> here std for 12 is small

# [1,3,12,50,77] ---> here std for 12 is large """


#------------------------------------------------------------------------------------------- 

# # To know the data 

# import pandas as pd 

# data = {
#     "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[20,22,24,32,33,44,42,23],
#     "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Salary":[20000,22000,24000,32000,33000,44000,42000,23000],
# }

# df = pd.DataFrame(data)

# print("Simple Dataframe")
# print(df)
# #-----------------------
# print("The shape of data")
# print(df.shape)
# #------------------------
# print("The column name of data")
# print(df.columns)

# # To show single column 
# name = df['Name']
# print(name)

# # To show multiple columns 

# subset = df[['Name', 'Age']]
# print("Name and age ")
# print(subset)


# ---------------------------------------------------------------------

# Conditions 

import pandas as pd 

data = {
    "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
    "Age":[20,22,24,32,33,44,42,23],
    "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
    "Salary":[20000,22000,24000,32000,33000,44000,42000,23000],
}

df = pd.DataFrame(data)

print("Simple Dataframe")
print(df)

#--------------------------------
# salary more than 30000
print("------------------------------------")
high_salary = df[df['Salary']>30000]
print(high_salary)

#--------------------------------
#  salary more than 30000 and age more than 40
print("------------------------------------")
filter = df[(df['Salary'] > 30000) & (df['Age'] > 40)]
print(filter)

#--------------------------------
#  salary more than 30000 or age more than 40
print("------------------------------------")
filter1 = df[(df['Salary'] > 30000) | (df['Age'] > 40)]
print(filter1)