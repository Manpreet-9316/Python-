import pandas as pd

# To apply the interpolate on column wise . 
data = {
    "Time" : [1,2,3,4,5],
    "Value" : [10, None, 30, None, 50]
}

df = pd.DataFrame(data)
print("Before interpulation :- ")
print(df)

print("After interpulation :- ")
df["Value"] = df["Value"].interpolate(method="linear")
print(df)

"""
1- timer series data
2- numeric data with trends
3- avoid droppping rows
"""