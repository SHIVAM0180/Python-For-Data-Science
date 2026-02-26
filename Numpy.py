#---------------------------------- Instroduction To Numpy ----------------------------------

# NumPy is a Python library.

# NumPy was created in 2005 by Travis Oliphant. It is an open source project and you can use it freely.

# NumPy is used for working with arrays.

# NumPy is short for "Numerical Python".

#-----------------------------------------------------------------

import numpy as np

arry = np.array([1,2,3,4,5])

print(arry)

#-----------------------------------------------------------------

import numpy as np

arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print(arr)

#-----------------------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5])

print(arr)

print(type(arr))

#-----------------------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[2] + arr[3]) # 7

#-----------------------------------------------------------------

import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])

print(arr)

print('2nd element on 1st row: ', arr[0, 1]) # 2

print('5th element on 2nd row: ', arr[1, 4]) # 10

# Negative Index

print('Last element from 2nd dim: ', arr[1, -1]) # 10

#-----------------------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4], ndmin=5)

print(arr)

print('number of dimensions :', arr.ndim) # 5

#---------------------- Slicing Array[Positive] ------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[1:5])

#-------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[4:]) # Start

print(arr[:4]) # End

#------------------ Negative Index -------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[-3:-1]) # 5 6

#----------------------------------------
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[1:5:2]) # 2 4

#----------------------------------------
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[::2]) # 1 3 5 7

#----------------- Slicing 2D Array ----------------------------------------------

import numpy as np

arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]]) # 1 2 3 4 5 
                                                    # 6 7 8 9 10

print(arr)

print(arr[1, 1:4]) # 7 8 9 

print(arr[0:2, 1]) # 2 7 # First Column Wise

print(arr[0:2, 1:4]) # 2 3 4
                    # 7 8 9
                    
#----------------- Data Type -------------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr.dtype) # int64

#---------------------------------------------

import numpy as np

arr = np.array(['apple', 'banana', 'cherry'])

print(arr.dtype) # <U6

#------------------------------------------------
import numpy as np

arr = np.array([1, 2, 3, 4], dtype='i4')

print(arr)

print(arr.dtype) #int32 # By Default Integer Type Is 64 i8 but I4 = 32
#------------------------------------------------
import numpy as np

arr = np.array([1, 2, 3, 4], dtype='S')

print(arr)

print(arr.dtype) #|S1

#------------------- Numpy Copy ----------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5])

x = arr.copy()

arr[0] = 42

print(arr) # Changed Origional Array

print(x) # Does Not Change Origional Array 

#--------------------------------- Numpy View ---------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5])

x = arr.view()

arr[0] = 42

print(arr)

print(x) # Change Origional Array

#---------------------- Numpy Copy Or View ----------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5])

x = arr.copy()

y = arr.view()

print(x.base) # None , Because It Is A Copy Of Original Array

print(y.base) # Original Array , Because It Is A View Of Original Array

#------------------------ Numpy Shape -----------------------------------------------------

import numpy as np

arr = np.array([[1, 2, 3, 4 ], [5, 6, 7, 8 ]]) # 1 2 3 4 
                                              # 5 6 7 8
print(arr)

print(arr.shape) # (2,4) 2 Rows And 4 Columns

#------------------------------------------------------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4], ndmin=5)

print(arr)

print('shape of array :', arr.shape) # (1, 1, 1, 1, 4)

#--------------------------- Reshape From 1-D to 2-D ---------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

newarr = arr.reshape(4, 3)

print(newarr) # 4 Rows And 3 Columns # 1 2 3
                                     # 4 5 6  
                                      # 7 8 9
                                      # 10 11 12

#------------------------- Reshape From 1-D to 3-D -----------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

newarr = arr.reshape(3, 4) # Fills The Array Column-Wise

print(newarr) # 3 Rows And 4 Columns # 1 2 3 4
                                     # 5 6 7 8  
                                      # 9 10 11 12  
#------------------- Convert 1D Array -------------------------------------
import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6],[7,8,9]])

newarr = arr.reshape(-1)

print(newarr) # 2D Or 3D Array Convert Using -1

#------------------------ Iterating 2-D Arrays -----------------------------------------

import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])

for x in arr:
  print(x)  # In a 2-D array it will go through all the rows.
  
#----------------------------------------------------------------------------------------

import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])

for x in arr:
  for y in x:
    print(y)
    
#--------------------- Iterating 3-D Arrays -----------------------------------------

import numpy as np

arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

for x in arr:
  print(x)  # Convert 3D Array To 2D Array

#-----------------------------------------------------------------------

import numpy as np

arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])

for x in arr:
  for y in x:
    for z in y:
      print(z)
      
#------------------- Joining NumPy Arrays -----------------------------

import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.concatenate((arr1, arr2))

print(arr) # [1,2,3,4,5,6]

#------------- Join 2D Array ----------------------------

import numpy as np

arr1 = np.array([[1, 2], [3, 4]])

arr2 = np.array([[5, 6], [7, 8]])

arr = np.concatenate((arr1, arr2), axis=1)

print(arr)

#--------------- Joining Arrays Using Stack Functions ------------------------------

import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.stack((arr1, arr2), axis=1)

print(arr)

#--------------------------- Stacking Along Rows Using [hstack()]----------------------------------

import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.hstack((arr1, arr2))

print(arr)

#-------------------------- Stacking Along Columns Using [vstack()] -----------------------------------------

import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.vstack((arr1, arr2))

print(arr)

#-------------------- Splitting NumPy Arrays ------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6 ])

newarr = np.array_split(arr, 2)

print(newarr)

#------------------------ Split Into Arrays ---------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])

newarr = np.array_split(arr, 3)

print(newarr)
#--------------------- Splitting 2-D Arrays ----------------------------

import numpy as np

arr = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]])

newarr = np.array_split(arr, 3)

print(newarr) # Split Into 3 Arrays

#--------------------- Searching Arrays -----------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 4, 4])

x = np.where(arr == 4)

print(x) # [3,5,6] Return Index Values Where 4 Is Found

#----------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

x = np.where(arr % 2 == 0)

print(x) #[1,3,5,7] Index Positions Where Even Numbers Are Found

#----------------- Search Sorted -------------------------

import numpy as np

arr = np.array([6, 8, 9])

x = np.searchsorted(arr, 7) #7 Insert Before 8 index Value

print(x) # 1
#-------------------------------
import numpy as np

arr = np.array([6,8,9,7])

x = np.searchsorted(arr, 6)

print(x) # 0 # 6 Before 6
#----------- Multiple Value --------------
import numpy as np

arr = np.array([1, 3, 5, 7])

x = np.searchsorted(arr, [2, 4, 6])

print(x) #[1,2,3] # 2 Before 3 ,4 Before 5 ,6 Before 7

#---------------------------------- Sorting Arrays -------------------------------------

import numpy as np

arr = np.array([3, 2, 0, 1])

print(np.sort(arr)) # [0 1 2 3]
#------------------------------------------------
import numpy as np

arr = np.array(['banana', 'cherry', 'apple'])

print(np.sort(arr)) # ['apple' 'banana' 'cherry']
#------------------------------------------------
import numpy as np

arr = np.array([True, False, True])

print(np.sort(arr)) # [False  True  True]

#--------------------------------- Sorting a 2-D Array ---------------------------------

import numpy as np

arr = np.array([[3, 2, 4], [5, 0, 1]])

print(np.sort(arr)) # Each Row Is Sorted Individually

#----------------------------------------- Filtering Arrays ---------------------------------------

import numpy as np

arr = np.array([41, 42, 43, 44])

x = [True, False, True, False]

newarr = arr[x]

print(newarr) # [41 43] Take True Index Values

#---------------------------------------- Creating Filter Directly From Array ------------------------------

import numpy as np

arr = np.array([41, 42, 43, 44])

filter_arr = arr > 42

newarr = arr[filter_arr]

print(filter_arr) # [False False  True  True]

print(newarr) # [43 44]
#--------------------------------------------

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])

filter_arr = arr % 2 == 0

newarr = arr[filter_arr]

print(filter_arr) # [False  True False  True False  True False]

print(newarr) # [2 4 6]

#-------------------- Numpy Random -------------------------

from numpy import random

x=random.randint(100, size=(5))

print(x) # Random 5 Values Between 0 To 100

#------------- 2D ------------------------

from numpy import random

x = random.randint(100, size=(3, 5))

print(x) # 3 Rows And 5 Columns

#------------------ rand() ---------------------

from numpy import random

x = random.rand(5)

print(x) # 5 Random Values Between 0 To 1
#---------------- 2D ------------------

from numpy import random

x = random.rand(3, 5)

print(x) # 3 Rows And 5 Columns

#------choice() method allows you to generate a random value based on an array of values-----------------

from numpy import random

x = random.choice([3, 5, 7, 9])

print(x) # Random Value From Given Array
#----------------------------------
from numpy import random

x = random.choice([3, 5, 7, 9], size=(3, 5))

print(x) # 3 Rows And 5 Columns Random Values From Given Array

#---------------------- Shuffling Arrays -------------------------

from numpy import random
import numpy as np

arr = np.array([1, 2, 3, 4, 5 ])

random.shuffle(arr) #shuffle() Method Changes The Original Array

print(arr) # Original Array Changes
#---------------------------------------------
from numpy import random
import numpy as np

arr = np.array([1, 2, 3, 4, 5 ])

print(random.permutation(arr)) # Returns A New Shuffled Array

print(arr) # original array will not change

#-------------------------- End Numpy.py ------------------------------