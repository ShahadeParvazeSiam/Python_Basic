# # Sorting data 
# # df.sort_values(by="Column_name", ascending = True / False , inplace = True)

# import pandas as pd 

# data = {
#     "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[20,22,24,32,33,44,42,23],
#     "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Performance_Score":[78,80,85,87,90,97,60,88],
#     "Salary":[20000,22000,24000,32000,33000,44000,42000,23000]
# }

# df = pd.DataFrame(data)
# print(df)

# # # sort by one column
# # df.sort_values(by="Age", ascending=False, inplace=True)

# # print(df)

# # sort by multiple column
# df.sort_values(by=["Name", "Age"], ascending=[True, False], inplace=True)
# print(df)

# ----------------------------------------------------------------------

# # we can perform aggration in a specific column 
# """df["column_name"].mean()/ .sum() / .min() / .max() and so on"""

# import pandas as pd 

# data = {
#     "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[20,22,24,32,33,44,42,23],
#     "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Performance_Score":[78,80,85,87,90,97,60,88],
#     "Salary":[20000,22000,24000,32000,33000,44000,42000,23000]
# }

# df = pd.DataFrame(data)
# print(df)

# avg_salary = df['Salary'].mean()
# print(avg_salary)

# min_salary = df['Salary'].min()
# print(min_salary)

# max_salary = df['Salary'].max()
# print(max_salary)

# sum_salary = df['Salary'].sum()
# print(sum_salary)

#-------------------------------------------------------------------------------------------

# # Group by 

# import pandas as pd 

# data = {
#     "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[22,22,40,30,30,40,40,22],
#     "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Performance_Score":[78,80,85,87,90,97,60,88],
#     "Salary":[20000,22000,24000,32000,33000,44000,42000,23000]
# }

# df = pd.DataFrame(data)
# print(df)

# grouped = df.groupby("Age")["Salary"].sum()
# print(grouped)

# """
# it group by age that is 
# 22,22,22 ----> 20000 + 22000 + 23000
# 30, 30 ----> 32000 + 33000
# 40,40,40 ----> 24000 + 44000 + 42000"""

# # group by multiple column 
# grouped = df.groupby(["Age", "Name"])["Salary"].sum()
# print(grouped)

# -----------------------------------------------------------------------------------------------------

# # Merging 
# # pd.merge(df1,df2, on="column_name", how = "type of join : left/right/inner/outer")

# import pandas as pd 

# data1 = {
#     "Id":[1,2,3,4,5,6,7,8],
#     "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
#     "Age":[22,22,40,30,30,40,40,22],
#     "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Performance_Score":[78,80,85,87,90,97,60,88],
#     "Salary":[20000,22000,24000,32000,33000,44000,42000,23000]
# }

# df1 = pd.DataFrame(data1)

# # Look Id number is different 


# data2 = {
#     "Id":[1,3,5,7,8,9,10,11],
#     "Name":['rafi', 'mahi', 'ovi', 'robi', 'bobi', 'samiya', 'papia', 'sha'],
#     "Age":[22,22,40,30,30,40,40,22],
#     "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur'],
#     "Performance_Score":[78,80,85,87,90,97,60,88],
#     "Salary":[20000,22000,24000,32000,33000,44000,42000,23000]
# }

# df2 = pd.DataFrame(data2)

# # left join
# df_merged = pd.merge(df1,df2, on="Id", how="left")
# print("Left Join")
# print(df_merged)

# # right join 
# df_merged1 = pd.merge(df1,df2, on="Id", how="right")
# print("Right Join")
# print(df_merged1)

# # Inner join
# df_merged2 = pd.merge(df1,df2, on="Id", how="inner")
# print("Inner Join")
# print(df_merged2)

# #Outer join
# df_merged3 = pd.merge(df1,df2, on="Id", how="outer")
# print("Outer Join")
# print(df_merged3)

# # Cross join
# df_merged4 = pd.merge(df1,df2, how="cross")  # Look : in cross join don't use the on = ""
# print("Cross Join")
# print(df_merged4)

# -----------------------------------------------------------------------------------------------

# # Concatenation
# # vertically ---> row wise
# # horizontally ----> column wise
# # pd.concat[df1,df2], axis = 0 or 1, ignore_index = True

# import pandas as pd 

# data1 = {
#     "Id":[1,2,3,4,5,6,7,8],
#     "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha']
# }
# df1 = pd.DataFrame(data1)


# data2 = {
#     "Id":[1,3,5,7,8,9,10,11],
#     "Name":['rafi', 'mahi', 'ovi', 'robi', 'bobi', 'samiya', 'papia', 'sha']
# }
# df2 = pd.DataFrame(data2)

# # concate row wise
# df_concate = pd.concat([df1,df2], axis = 0 , ignore_index = True)
# print(df_concate)

# print("---------------------------")

# # concate column wise
# df_concate1 = pd.concat([df1,df2], axis = 1 , ignore_index = True)
# print(df_concate1)



