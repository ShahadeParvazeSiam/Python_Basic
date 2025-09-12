# # Adding column 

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

# # Add a new column that is "Bonus"

# df["Bonus"] = df['Salary'] * 0.1
# print(df)

# # using insert() we can add a column in a specific index 
# # df.insert(loc, "Colunm_name", data)

# df.insert(0, "Employee_id", [1,2,3,4,5,6,7,8])
# print(df)

# #---------------------------
# # Update the salary of first person 
# # df.loc[row_index, "column_name"] = new_value

# df.loc[0,"Salary"] = 50000
# print(df)

# # update the full column 
# # increase salary 10% for all

# df['Salary'] = df['Salary'] * 1.10
# print(df)

# # removing unnecessary column
# # df.drop(columns=["column_name","more column name if want"], inplace =True or False)

# df.drop(columns=["Performance_Score"], inplace=True)
# print(df)



