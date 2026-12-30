# que 1
import numpy as np
arr = np.array([117,118,124,125,126],dtype = np.int8)
print("Array ItemSize : ",arr.itemsize)

# que 2
import numpy as np
arr = np.array([535,688,9300,233,32000],dtype = np.int16)
print("Array ItemSize : ",arr.itemsize)

# que 3
import numpy as np
arr = np.array([3242,52346245,562334,65352523],dtype = np.int32)
print("Array ItemSize : ",arr.itemsize)

# que 4
import numpy as np
arr = np.array([345547385785345,2357836724543423453,4837586474556434565],dtype = np.int64)
print("Array ItemSize : ",arr.itemsize)

# que 5
import numpy as np
arr = np.array([533432534223.524,6842.0,93.564,23.657,32],dtype = np.float32)
print("Array ItemSize : ",arr.itemsize)

# que 6
import numpy as np
arr = np.array([10.5, 20.5, 30.5, 40.5], dtype=np.float64)
print("Array ItemSize : ",arr.itemsize)

# que 7
import numpy as np
arr1 = np.array([10, 20, 30], dtype=np.int8)
arr2 = np.array([10, 20, 30], dtype=np.int32)
arr3 = np.array([10.5, 20.5, 30.5], dtype=np.float32)
arr4 = np.array([10.5, 20.5, 30.5], dtype=np.float64)

print("Array 1 ItemSize : ",arr.itemsize)
print("Array 2 ItemSize : ",arr.itemsize)
print("Array 3 ItemSize : ",arr.itemsize)
print("Array 4 ItemSize : ",arr.itemsize)
# itemsize represt the memory occupied by one element.
# diffrent data type require diffrent amount of memory.

# que 8
import numpy as np
arr1 = np.array([10, 20, 30, 40], dtype=np.int32)
arr2 = np.array([10, 20, 30, 40], dtype=np.int64)

print("Array 1 ItemSize : ",arr.itemsize)
print("Array 2 ItemSize : ",arr.itemsize)
# Both arrays contain the same number of elements.
# However, their itemsize differs because their dtypes differ.

# que 9
import numpy as np
arr = np.array([10, 20, 30, 40, 50], dtype=np.int32)
print("Data Type : ",arr.dtype)
print("Item Size : ",arr.itemsize)
print("Size : ",arr.size)

# que 10
arr = np.array([10, 20, 30, 40, 50], dtype=np.int32)
print("Item Size : ",arr.itemsize)
print("size : ",arr.size)
print("Total Memory:", arr.size*arr.itemsize)