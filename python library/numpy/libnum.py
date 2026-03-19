# # Numpy :-

# #1. convert from other python structures :-
import numpy as np


#BASIC FUNCTIONS :-
# # myarr = np.array([[3,4, 56, 78, 2],[3,4,0,0,0]])
# # print(myarr)
# # print(myarr[0,1])   # execcs specific element
# # print(myarr.shape)   # print shape ex. 1d 2d 3d 
# # print(myarr.size)   # print size of array
# # print(myarr.dtype)  #print int size or type

# # myarr[0,1] = 8     #change the number 
# # print(myarr[0,1])

# # 2. intrinsic numpy array creation of objects (eg. , arrange, ones , zeros, etc.)

# listarray = np.array([[3,2,1],[5,4,6]])
listarray = np.array([3,2,1])

# # print(listarray)
# # print (listarray.dtype) #data type of element
# f_array = listarray.astype(float) # convert data type of element
# print(f_array)
# # print(listarray.shape)
# # print(listarray.size)


# zeros = np.zeros((2, 5)) # make diffult array using zeros which can replace in futer with orignal data
# filled_arr = np.full((2, 5), 7) # make diffult array using specific elements which can replace in futer with orignal data
# identity_matrix = np.eye(3) # to make identity matrix to make certain size
# print(identity_matrix)
# print(zeros)
# print(filled_arr)
# print(zeros.dtype)
# print(zeros.size)
# print(zeros.shape)

# rng =  np.arange(99)
# print(rng)
# print(rng.reshape(3, 33))
# print(rng.ravel())

# # lspace = np.linspace(1,5,4)
# # print(lspace)

# # emp = np.empty((2,4))
# # print(emp)

# # ide = np.identity(10)
# # print(ide)
# # print(ide.shape)


# x = [[1,2,3],[4,9,6],[7,5,9]]
# y = [[1,2,3],[3,1,3],[2,4,2]]
# x = [[5,4,3,2,1]]
# ar = np.array(x)
# ar2 = np.array(y)
# print("ar :- " , ar)
# print("ar2 :- " , ar2)

# # print(ar.sum(axis = 0)) #colum wise addition
# print(ar.sum(axis = 1)) #row wise addition
# print(ar.T)  # to transpose the array or matrix

# print(ar.flat)
# for item in  ar.flat:
#     print(item)   # to show the all elements

# TO CHECK THE NUMBER OF DIMENSIONS:-
# ar_3d = np.array([[[1,2],[2,3],[4,5],[7,8]]])
# print (ar.ndim)
# print(ar.ndim) # show the dimision of array

# print(ar.size) # show the size of array
# print(ar.nbytes) # show the how mwnt bytes your array can taken

#---------------------------------------------------------------------------------------------------------------------------------------
#AGGREGATION FUNCTIONS :-

# print(ar.mean()) # to find the mean or avaerge of array
# print(ar.argmax()) # show the which index that highest value
# print(ar.argmax(axis = 0)) # show the which index that highest value in column wise
# print(ar.argmax(axis = 1)) # show the which index that highest value in row wise
# print(ar.argmin()) # show the which index that minimmum value
# print(ar.argsort()) # to sort the all array but show their index number not actuall elements
# print(ar.std()) # to calculate standerd division 
# print(ar.var()) # to calculate varience


# print(ar.ravel())

#------------------------------------------------------------------------------------------------------------------------
#ARITHMATIC OPERATIONS :-
# print(ar+ar2) #perfom arithmatic opertion like +, -, * , etc.
# print(np.where(ar>5))


# -----------------------------------------------------------------------------------------------------------------------
# INDEXING & SCICING :-
# arr = np.array([10,20,30,40,50])

# print(arr[0]) # accecing element
# print(arr[:4])
# print(arr[::2])
# print(arr[::-1]) #to reverce the array
# print(arr[[0, 4, 2]]) #fencing indexing
# print(arr[arr> 30]) #filtering 

#RESHAPEING (if dimensions match)
# arr = np.array([1,2,3,4,5,6])
# reshaped_arr = arr.reshape(2,3)
# print(reshaped_arr)


# ---------------------------------------------------------------------------------------------
# INSERTION:-
# np.insert(array, index, value, axis=none)
# if axis=0 row wise
# if axis=1 column wise
#                              insertion in 1d array
# arr = np.array([1,2,3,4,5,6])
# print(arr)
# new_arr = np.insert(arr, 2, 30)
# print(new_arr)

#                             insertion in 2d array
# arr_2 = np.array([[1,2],[3,4]])
#insert a new row
# new_arr = np.insert(arr_2, 1, [5,6], axis=None) # flatter wise
# new_arr = np.insert(arr_2, 1, [5,6], axis=0) #row wise
# new_arr = np.insert(arr_2, 1, [5,6], axis=1) #column wise
# print(new_arr)

# #                                 APPANDING
# arr = np.array([10,20,30,40])
# new_arr = np.append(arr, 7)
# print(new_arr)

 #                                 Concatintion
""" 
np.concatenate((arr1, arr2), axis=0 or 1) 

axis -> 0 (vertical stacking)
axis -> 1 (horizontal stacking)
"""

# arr_1 = np.array([1,2,3])
# arr_2 = np.array([4,5,6])

# new_arr = np.concatenate((arr_1, arr_2), axis = 0)
# print(new_arr)

# -----------------------------------------------------------------------------------------
#                                  deletetion
"""
np.delete(arr, index, axis = None)
None -> flatter array
"""
#  1D array:-
# arr = np.array([1,2,3,4,5,6])
# new_arr = np.delete(arr, 4, axis=0)
# print(new_arr)

# 2D array
# arr = np.array([[1,2],[3,4]])
# new_arr = np.delete(arr, 1, axis=0) # row wise
# # new_arr = np.delete(arr, 1, axis=1)  #column wise
# print(new_arr)

# ------------------------------------------------------------------------------------------
#                                   Stacking & splitting
"""
use to mearge
vertical -> vstack()     // row wise
horizontal -> hstack()  // column wise
"""
# arr_1 = np.array([1,2,3])
# arr_2 = np.array([4,5,6])

# print(np.vstack((arr_1, arr_2))) #verticaly
# print(np.hstack((arr_1, arr_2))) #horizontaly


"""
SPLITING :-
np.split(array, parts)  #for equal spliting
np.hsplit()  #for horizontaly spliting
np.vsplit()  #for verticaly spliting
"""
# arr = np.array([1,2,3,4,5,6])
# print(np.split(arr, 3))



# ------------------------------------------------------------------------------------------
#                                   Broadcasting

# prices = np.array([100,200,300])
# discount = 10

# final_prices = prices - ((prices * discount)/100)
# print(final_prices)

#1. array addition:-
# arr = np.array([[1,2,3],[3,4,5]])
# vector= np.array([10,20,30])

# result = arr + vector
# print(result)


#                            vectorization
# slow:- 
# list_1 = [1,2,3,4]
# list_2 = [5,6,7,8]
# result = [x+y for x,y in zip(list_1, list_2)]
# print(result)

#fast:-
# arr_1 = np.array([1,2,3])
# arr_2 = np.array([4,5,6])

# result = arr_1+arr_2
# print(result)


# ---------------------------------------------------------------------------------------------
#                                  HANDLING MISSING VALUES
""" 
To check any value is missing 
np.isnan(array) 
true -> value is missing
"""
# arr = np.array([1, 2, np.nan, 4, np.nan, 6])
# print(np.isnan(arr))

"""
To replce the missing values we use
np.nan_to_num(arr, nan=value)  deflut_value -> 0
"""

arr = np.array([1, 2, np.nan, 4, np.nan, 6])
cleaned_arr = np.nan_to_num(arr, nan=100)
print(cleaned_arr)

"""
To handle infinite values we use
np.isinf(array) 
"""

arr = np.array([1,2, np.inf, 4,6, -np.inf, 7])
print(np.isinf(arr))
cleaned_arr = np.nan_to_num(arr, posinf=1000, neginf=-1000)
print(cleaned_arr)