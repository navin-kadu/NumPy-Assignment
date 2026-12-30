# que 1
import numpy as np
arr = np.array([10, 20, 30, 40, 50])
new = arr.astype(np.float32)
print("New array : ",new)
print("new array data Type : ",new.dtype)

# que 2
import numpy as np
arr = np.array([100, 200, 300, 400])
new = arr.astype( np.float64)
print("New array : ",new)
print("new array data Type : ",new.dtype)

# que 3
import numpy as np
arr = np.array([10.5, 20.5, 30.5, 40.5])
new = arr.astype(np.int32)
print("New array : ",new)
print("new array data Type : ",new.dtype)

# que 4
import numpy as np
arr = np.array([5.8, 10.4, 15.9, 20.2])
new = arr.astype(np.int64)
print("Origenal value : ",arr)
print("New array : ",new)


# que 5
import numpy as np
arr = np.array([10,20,30,40])
new = arr.astype(np.float32)

print("before conversion : ",arr)
print("after conversion : ",new)

# que 6
import numpy as np
arr = np.array([1.25, 2.50, 3.75, 4.25])
new = arr.astype(np.float32)
print("data type of arr : ",arr.dtype)
print("data type of new :",new.dtype)

# que 7
import numpy as np
arr = np.array( [10, 20, 30])
new = arr.astype(np.float32)

print("arr data type : ",arr.dtype)
print("new array data type : ",new.dtype)
# so the original array still has its original dtype after conversion.

# que 8
import numpy as np
arr = np.array([7.8, 9.6, 12.4, 15.9])
new = arr.astype(np.int32)

print("Array before conversion : ",arr)
print("Array after converson : ",new)
# The fractional parts are truncated, not rounded,
# during float-to-integer conversion.

# que 9
import numpy as np
arr = np.array([10, 20, 30, 40])
new_array1 = arr.astype(np.float32)
new_array2 = new_array1.astype(np.float64)
new_array3 = new_array2.astype(np.int32)

print("Original Array : ",arr)
print("Original Array data type : ",arr.dtype)

print("new_Array1 : ",new_array1)
print("new_Array1 data type : ",new_array1.dtype)

print("new_Array2 : ",new_array2)
print("new_Array2 data type : ",new_array2.dtype)

print("new_Array3 : ",new_array3)
print("new_Array3 data type : ",new_array3.dtype)

# que 10
import numpy as np
arr = np.array([10.75, 20.50, 30.25, 40.90])
new = arr.astype(np.int32)

print("Qriginal array : ",arr)
print("Original array data type : ",arr.dtype)

print("new array : ",new)
print("new array data type : ",new.dtype)
# Fractional parts are truncated during conversion,
# so decimal information is lost and values are not rounded.

# que 11
import numpy as np
arr = np.array([10, 20, 30, 40, 50])
new = arr.astype(np.float32)

print("original array : ",arr)
print("data type of original array : ",arr.dtype)

print("new array : ",new)
print("new array data type : ",new.dtype)

# que 12
import numpy as np
arr = np.array([100, 200, 300, 400])
new = arr.astype(np.float64)

print("original array data type : ",arr.dtype)
print("new array data type : ",new.dtype)

# que 13
import numpy as np
arr = np.array([10.5, 20.5, 30.5, 40.5])
new = arr.astype(np.int32)

print("original array : ",arr)
print("new array : ",new)

# que 14
import numpy as np
arr = np.array([5.8, 10.4, 15.9, 20.2])
new = arr.astype(np.int64)
print("Original array : ",arr)
print("Converted Array : ",new)

# que 15
import numpy as np
arr = np.array([10, 20, 30, 40])
new = arr.astype(np.float32)
print("Data type before conversion : ",arr.dtype)
print("Data Type after conversion : ",new.dtype)

# que 16
import numpy as np
arr = np.array([1.25, 2.50, 3.75, 4.25])
new = arr.astype(np.float32)

print("Data type before conversion : ",arr.dtype)
print("Data Type after conversion : ",new.dtype)

# aue 17
import numpy as np
arr = np.array([10, 20, 30])
new = arr.astype(np.float32)

print("original array data type : ",arr.dtype)
print("new array data type : ",new.dtype)
# After conversion, the original array (arr) retains its
# original data type because the converted array is stored
# in a new variable called new.

# que 18
import numpy as np
arr = np.array([7.8, 9.6, 12.4, 15.9])
new = arr.astype(np.int32)
print("original array : ",arr)
print("new array : ",new)
# Fractional parts are truncated during conversion,
# so decimal information is lost and values are not rounded.

# que 19
import numpy as np
arr = np.array([10, 20, 30, 40])
new = arr.astype(np.float32)
new1 = new.astype(np.float64)
new2 = new1.astype(np.int32)

print("arr : ",arr)
print("arr data type : ",arr.dtype)

print("new array : ",new )
print("new array data type : ",new.dtype)

print("new 1 array : ",new1)
print("new 1 array data type : ",new1.dtype)

print("new 2 array : ",new2)
print("new 2 array data type : ",new2.dtype)

# que 20
import numpy as np
arr = np.array([10.75, 20.50, 30.25, 40.90])
new = arr.astype(np.int32)

print("original array : ",arr)
print("data type of original array : ",arr.dtype)

print("new array : ",new)
print("new array data type : ",new.dtype)
# During float-to-integer conversion, fractional parts are truncated.
# Therefore, decimal information is lost and values are not rounded.
