import pandas as pd

# pd.merge(df1, df2, on="Column_name", how="type_of_merge")
# customers data frame:-
df_customers = pd.DataFrame({
    "Customer_ID" : [1,2,3],
    "Name" : ["Remas", "suresh", "kalpesh"]
})

# order data frame:-
df_order = pd.DataFrame({
    "Customer_ID" : [1,2,4],
    "Order_Amount" : [250,350,450]
})

# merge
df_mearged = pd.merge(df_customers, df_order, on="Customer_ID", how="inner")
print("inner join :- ")
print(df_mearged)

print("outer join :- ")
df_mearged = pd.merge(df_customers, df_order, on="Customer_ID", how="outer")
print(df_mearged)

print("left join :- ")
df_mearged = pd.merge(df_customers, df_order, on="Customer_ID", how="left")
print(df_mearged)

print("right join :- ")
df_mearged = pd.merge(df_customers, df_order, on="Customer_ID", how="right")
print(df_mearged)

