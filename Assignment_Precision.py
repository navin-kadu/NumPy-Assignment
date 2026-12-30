# que 1
import numpy as np
arr = np.array([32.4,54.5,23.4,8.5,64.])
print("Array : ",arr)

# que 2
import numpy as np
arr = np.array([32.4,54.5,23.4,8.5,64.],dtype = np.float32)
print("Array : ",arr)
print("Data Type : ",arr.dtype)

# que 3
import numpy as np
arr = np.array([32.4,54.5,23.4,8.5,64.],dtype = np.float64)
print("Array : ",arr)
print("Data Type : ",arr.dtype)

# que 4
import numpy as np
arr1 = np.array([32.4,54.5,23.4,8.5,64.],dtype = np.float32)
arr2 = np.array([32.4,54.5,23.4,8.5,64.],dtype = np.float64)
print("Array_1 : ",arr1)
print("Data Type of array 1 : ",arr1.dtype)

print("Array_2 : ",arr2)
print("Data Type of array 2 : ",arr2.dtype)

# que 5
import numpy as np
arr = np.array([32.4,54.5,23.4,8.5,64.])
print("Data type of array : ",arr.dtype)

# que 6
import numpy as np
arr = np.array([1.345232145675432,23.5678754321,3.7654335433463465])
a1 = arr.astype(np.float32)
a2 = arr.astype(np.float64)

print(a1)
print(a2)

# float32 provides approximately 6-7 significant decimal digits.
# float64 provides approximately 15-16 significant decimal digits.

# que 7
import numpy as np
arr = np.array([1.345232145675432,23.5678754321,3.7654335433463465],dtype = np.float32)
print("data type : ",arr.dtype)
print("size : ",arr.itemsize)

# que 8
import numpy as np
arr = np.array([1.345232145675432,23.5678754321,3.7654335433463465],dtype = np.float64)
print("data type : ",arr.dtype)
print("size : ",arr.itemsize)

# que 9
import numpy as np
arr1 = np.array([10.5, 20.5, 30.5, 40.5], dtype=np.float32)
arr2 = np.array([10.5, 20.5, 30.5, 40.5], dtype=np.float64)

print("Float32 Array:", arr1)
print("Float64 Array:", arr2)

print("Float32 dtype:", arr1.dtype)
print("Float64 dtype:", arr2.dtype)

print("Float32 Memory:", arr1.nbytes)
print("Float64 Memory:", arr2.nbytes)

# float32 uses 4 bytes per element.
# float64 uses 8 bytes per element.
# Therefore, float64 requires twice the memory of float32.

# que 10
import numpy as np
values = [10.123456789, 20.987654321, 30.123456789]

arr32 = np.array(values, dtype=np.float32)
arr64 = np.array(values, dtype=np.float64)

print("Float32 Array:", arr32)
print("Float32 dtype:", arr32.dtype)
print("Float32 Memory:", arr32.nbytes)

print("Float64 Array:", arr64)
print("Float64 dtype:", arr64.dtype)
print("Float64 Memory:", arr64.nbytes)

# float32 provides approximately 6-7 significant digits
# and requires 4 bytes per element.
# float64 provides approximately 15-16 significant digits
# and requires 8 bytes per element.
# Higher precision requires more memory.