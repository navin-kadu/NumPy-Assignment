# que 1
import numpy as np
arr1 = np.array([1,2,3,4,5],dtype = np.int8)

# que 2
import numpy as np
arr2 = np.array([1,2,3,4,5],dtype = np.int16)

# que 3
import numpy as np
arr3 = np.array([10,20,30,40,50],dtype = np.int32)

# que 4
import numpy as np
arr4 = np.array([100,200,300,400,500],dtype = np.int64)

# que 5
print("Data Type Of array 1 : ",arr1.dtype)
print("Data Type Of array 2 : ",arr2.dtype)
print("Data Type Of array 3 : ",arr3.dtype)
print("Data Type Of array 4 : ",arr4.dtype)

print("ItemSize Of Array 1 : ",arr1.itemsize)
print("ItemSize Of Array 2 : ",arr2.itemsize)
print("ItemSize Of Array 3 : ",arr3.itemsize)
print("ItemSize Of Array 4 : ",arr4.itemsize)

# que 6
import numpy as np
arr = np.array([-128,-100,0,125,127],dtype = np.int8)
print("Data Type : ",arr.dtype)

# que 7
import numpy as np
arr = np.array([0,40,75,123,200,255],dtype = np.uint8)
print("Data type : ",arr.dtype)

# que 8
import numpy as np
arr = np.array([0,40,75,123,200,255],dtype = np.uint8)
print("Data type : ",arr.dtype)
print("ItemSize : ",arr.itemsize)

# que 9
import numpy as np
arr1 = np.array([-100,25,100,119,125],dtype = np.int8)
arr2 = arr1.astype(np.int16)

print("Total memery (arr1) : ",arr1.nbytes)
print("Total memery (arr2) : ",arr2.nbytes)
# arr2 take more memery

# que 10
import numpy as np

arr1 = np.array([10, 20, 30], dtype=np.int8)
arr2 = np.array([10, 20, 30], dtype=np.int16)
arr3 = np.array([10, 20, 30], dtype=np.int32)
arr4 = np.array([10, 20, 30], dtype=np.int64)

print("Data Type of array1:", arr1.dtype)
print("ItemSize of array1:", arr1.itemsize)
print("Memory Required for array1:", arr1.nbytes, "bytes")


print("Data Type of array2:", arr2.dtype)
print("ItemSize of array2:", arr2.itemsize)
print("Memory Required for array2:", arr2.nbytes, "bytes")


print("Data Type of array3:", arr3.dtype)
print("ItemSize of array3:", arr3.itemsize)
print("Memory Required for array3:", arr3.nbytes, "bytes")