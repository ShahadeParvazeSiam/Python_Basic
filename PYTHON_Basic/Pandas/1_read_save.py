# # Read data 

# import pandas as pd 

# # df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# # print(df)

# #----------------------------------
# # df1 = pd.read_excel("SampleSuperstore.xlsx")

# # print(df1)

# #----------------------------------
# df2 = pd.read_json("sample_Data.json")

# print(df2)

#---------------------------------------------------------------------

# To save data 

import pandas as pd 

data = {
    "Name":['siam', 'shahed', 'parvez', 'nourin', 'alom', 'samiya', 'papia', 'sha'],
    "Age":[20,22,24,32,33,44,42,23],
    "City":['tongi','gazipur','auchpara','dewra','dhanmondi','uttara','airport', 'mirpur']
}

df = pd.DataFrame(data)
print(df)

# Now save 
# df.to_csv("info.csv")
#or
# df.to_excel("info.xlsx")
#or
# df.to_json("info.json")

# if you dont want index number 

# df.to_csv("info.csv", index= False)