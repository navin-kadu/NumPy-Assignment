# solution 1
import numpy as np
arr1 = np.array([-128, -100 , 0 , 125 , 127],dtype = np.int8)

# solution 2
import numpy as np
arr2 = np.array([12,3,4,6,7],dtype = np.int8)

# solution 3
import numpy as np
arr3 = np.array([1234,5455,6433,8675],dtype = np.int16)

# solution 4
print("Data Type : ",arr1.dtype)

# solution 5
import numpy as np
arr1 = np.array([120,125,127],dtype = np.int8)
arr2 = arr1 + 1
print(arr2)
print("Data Type : ",arr2.dtype)

# solution 6 
import numpy as np
arr1 = np.array([32760,32765,32767],dtype = np.int16)
arr2 = arr1 + 1
print(arr2)
print("Data Type : ",arr2.dtype)

# solution 7
import numpy as np
print("int8 raange : ")
print(np.iinfo(np.int8).min ,"to",np.iinfo(np.int8).max)
print("int16 range : ")
print(np.iinfo(np.int16).min ,"to",np.iinfo(np.int16).max)

# solution 8
import numpy as np
arr1 = np.array([100, 50], dtype=np.int8)
result1 = arr1 + 50
print("int8 Result:", result1)

arr2 = np.array([100, 50], dtype=np.int16)
result2 = arr2 + 50
print("int16 Result:", result2)

# solution 9
import numpy as np
arr = np.array([150, 200, 250], dtype=np.int32)
result = arr + 100
print("Original Array:", arr)
print("After Addition:", result)

# solution 10
import numpy as np
info8 = np.iinfo(np.int8)
print("int8")
print("Bit Size:", info8.bits)
print("Item Size:", np.dtype(np.int8).itemsize, "bytes")
print("Range:", info8.min, "to", info8.max)

info16 = np.iinfo(np.int16)
print("int16")
print("Bit Size:", info16.bits)
print("Item Size:", np.dtype(np.int16).itemsize, "bytes")
print("Range:", info16.min, "to", info16.max)

info32 = np.iinfo(np.int32)
print("int32")
print("Bit Size:", info32.bits)
print("Item Size:", np.dtype(np.int32).itemsize, "bytes")
print("Range:", info32.min, "to", info32.max)