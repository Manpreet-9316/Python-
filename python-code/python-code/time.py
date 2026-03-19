import time

timestamp = time.strftime('%H:%M:%S')
print("Current Time =", timestamp)

hour = int(time.strftime('%H'))

print(hour) 
if (hour < 12):
    print("Good Morning")
elif (hour < 18):
    print("Good afternoon")
else:
    print("Good night")


# arr = [1 ,10, 2, 2, 4, 5, 5, 8, 8, 9]
# solve = list(set(arr))
# print(solve)