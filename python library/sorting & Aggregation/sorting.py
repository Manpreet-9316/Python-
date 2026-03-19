#Sorting Data 
# Sorting data 1 column sort_value()
# df.sort_value(by= "Column Name", True/False, inplace = True)

import pandas as pd 

data = {
    "Name" : ["Mani", "Dev", "Raj", "Nav", "Jay"],
    "Age" : [18, 19, 17, 20, 21],
    "Salary" : [48000,75000,93000, 75000, 58000]
}

df = pd.DataFrame(data)
# df.sort_values(by="Age", ascending=False, inplace=True)
# # sorted age bt descending choose :- False , and for ascending choose :- True 
# print(df)

# df.sort_values(by=["Age", "Salary"], ascending = [False, True], inplace = True)
# print(df)

#summaary  method:-
"""
df["Column_name"].mean()
df["Column_name"].sum()
df["Column_name"].min()
df["Column_name"].max()
"""
# avg_salary = df["Salary"].mean()
# print(avg_salary)

#groupped :-
# grouped = df.groupby("Age")["Salary"].sum()
# grouped = df.groupby("Salary")["Age"].sum()

#grouping on multiple columns :-
grouped = df.groupby(["Age", "Name"])["Salary"].max()
#  
print(grouped)