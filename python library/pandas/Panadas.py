import pandas as pd

#read file
# df = pd.read_csv("F:\programs\python-code\python library\sales_data_sample.csv", encoding="latin1")
# print(df)

#create Dataframe
# data = {
#     "Name" : ['Mani','Dev', 'Raj'],
#     "Age" : [18,19,18],
#     "City" : ['Mumbai', 'Delhi', 'Punjab']
# }

# df = pd.DataFrame(data)
# print(df)

#to save the dataframe or file:-
# df.to_csv("python library\output.csv", index=False)  #index=False -> to remove 0,1,2 indexing numbers
# df.to_excel(r"python library\output.xlsx", index= False)  #in excel formet
# df.to_json("python library\output.json", index= False)  #in excel formet


#---------------------------------------------------------------------------------------------------------------
"""
Explor the data:-
  1- Understand the data set
  2- identify the problems
  3- plan next steps
"""

# to see the rows:-
# head(n) number of lines (defult 5 lines)
# tail(n) number of lines (defult 5 lines)

# df = pd.read_json("F:\programs\python-code\python library\sample_Data.json", encoding="latin1")
# print(df.head(5))

# print("Disply Last 10 rows :-")
# print(df.tail(5))
# print("Disply first 10 rows :-")


## info of file :-
# df = pd.read_json("F:\programs\python-code\python library\output.json", encoding="latin1")
# print("Display the info of data set")
# print(df.info())

# --------------------------------------------------------------------------------------------------------------------------------
#Discribe method :-
#create Dataframe
# data = {
#     "Name" : ['Mani','Dev', 'Raj','Prabh', 'Ajay', 'Harman', 'Aman', 'Navdeep', 'Jay'],
#     "Age" : [18,19,18,18, 20, 18, 17, 19, 16],
#     "Salary" :[30000, 40000, 50000, 65000, 23000, 80000, 75000, 55000, 45000],
#     "Performence Score" : [85,90,75,65,98,87,79,60,95]
# }

# df = pd.DataFrame(data)
# print(f"shape : {df.shape}")
# print(f"columns : {df.columns}")
# print(df)
# print("Descriptive statistics :- ")
# print(df.describe())

"""
1- select specific column
    1- a series
    2- dataframe multiple columns of data
    ex- 
       column = df["column Name"]
       subset = df["column1", "column2", "..."]
2- filter rows
    1- boolen indexing
    ex- based on single condition
       filtered_row = df[df["column name"] condition]
       filtered_row = df[df["salary"] >5000 ]

    ex- based on multiple conditions
       filtered_row = df[(df["salary"] >5000) & (df["column2"] < 8000) ]
       
3- combine multiple conditions
"""
#create Dataframe
# data = {
#     "Name" : ['Mani','Dev', 'Raj','Prabh', 'Ajay', 'Harman', 'Aman', 'Navdeep', 'Jay'],
#     "Age" : [18,19,18,18, 20, 18, 17, 19, 16],
#     "Salary" :[30000, 40000, 50000, 65000, 23000, 80000, 75000, 55000, 45000],
#     "Performence Score" : [85,90,75,65,98,87,79,60,95]
# }

# df = pd.DataFrame(data)
# print("Simple Dataframe :- ")
# print(df)
# # selecting single column :-
# print("Names (Single column return series) :- ")
# name = df["Name"]
# print(name)
 
# # selecting multiple columns :-
# subset = df[['Name', 'Age']]
# print("\nsubset (multiple columns) :-")
# print(subset)

###     Rows filter :- 
# create Dataframe
# data = {
#     "Name" : ['Mani','Dev', 'Raj','Prabh', 'Ajay', 'Harman', 'Aman', 'Navdeep', 'Jay'],
#     "Age" : [18,19,18,18, 20, 18, 17, 19, 16],
#     "Salary" :[90000, 40000, 50000, 65000, 23000, 80000, 75000, 55000, 45000],
#     "Performence Score" : [95,90,75,92,88,87,79,60,85]
# }

# df = pd.DataFrame(data)
# # print("Simple Dataframe :- ")
# # print(df)
# # FOr single row and one condition :-
# high_salary = df[df["Salary"] > 50000]
# print("\nEmployess with salary > 50000 :-")
# print(high_salary)

# # Apply multiple conditions :-
# filtered = df[(df['Salary'] > 50000) & (df["Age"] > 17)]
# print("\nEmployess with salary > 50000 and age > 17:-")
# print(filtered)

# # Apply multiple conditions using OR :-
# filtered_or = df[(df['Salary'] > 50000) | (df["Performence Score"] > 90)]
# print("\nEmployess with salary > 50000 or performence > 80:-")
# print(filtered_or)

#Adding column in dataframe 
# create Dataframe
# data = {
#     "Name" : ['Mani','Dev', 'Raj','Prabh', 'Ajay', 'Harman', 'Aman', 'Navdeep', 'Jay'],
#     "Age" : [18,19,18,18, 20, 18, 17, 19, 16],
#     "Salary" :[90000, 40000, 50000, 65000, 23000, 80000, 75000, 55000, 45000],
#     "Performence Score" : [95,90,75,92,88,87,79,60,85]
# }

# df = pd.DataFrame(data)
#adding column using simple method :-
#      syntax :- df["column_name"] = some_data
# df["Bonus"] = df["Salary"] * 0.1
# print(df)

#using insert method to add column at specfic place :- df.insert(location, "Column_name", Data)
# data = df["Salary"] * .1
# df.insert(3, "Bonus", data)
# print(df)

# ------------->   to update the values :- 
# update single value :- df[row_number, "column_name"] = new value
# df.loc[2, "Salary"] = 70000
# print(df)

# to update multiple value :-
#  For ex : incresing the salary by 5% :-
# df["Salary"] = df["Salary"] * 1.05
# print("Updtaed salary column :-")
# print(df)


# ------------->   to remove the column :- df.drop(column = ["column_name"], inplace = true) if we pass ture it modifiy the orignal dataframe if we write false then they make new datframe.
#To remove the single column :- 
# df.drop(columns = ["Performence Score"], inplace = True)
# print(df)

 


# ----> To handle the missing data :-
# create Dataframe
data = {
    "Name" : ['Mani','Dev', "Nav",'Prabh', 'Ajay', 'Harman', 'Aman', 'Navdeep', 'Jay'],
    "Age" : [18,19,None,18, 20, 18, 17, 19, 16],
    "Salary" :[90000, 40000, None, 65000, 23000, 80000, 75000, 55000, 45000],
    "Performence Score" : [95,90,None,92,88,87,79,60,85]
}

df = pd.DataFrame(data)
# print(df.isnull())
print(df.isnull().sum)

#TO REMOVE THE NONE IN ROWS OR COLUMNS
# df.dropna(inplace = True)
# print (df)

# to fill the missing data :-
# df.fillna(0, inplace = True)
# df["Age"].fillna(df["Age"].mean(), inplace=True)
# print(df)


# interpolation :- to add astimted value on position none :-
df.interpolate(method = "linear", axis= 0, inplace=True)
print(df)
