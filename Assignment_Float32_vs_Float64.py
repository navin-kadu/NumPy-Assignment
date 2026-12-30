# que 1
import numpy as np
arr1 = np.array([10.5, 20.75, 30.25, 40.50, 50.90], dtype=np.float32)
print("Array : ",arr1)

# que 2
import numpy as np
arr2 = np.array([10.5, 20.75, 30.25, 40.50, 50.90], dtype=np.float64)
print("Array : ",arr2)

# que 3
print("Data type of arr1 : ",arr1.dtype)
print("Data type of arr2 : ",arr2.dtype)

# que 4
print("ItemSize of arr1 : ",arr1.itemsize)
print("ItemSize of arr2 : ",arr2.itemsize)

# que 5
import numpy as np
arr = np.array([21.2,43.4,654.4,45.2,53.7,5.2,9.6,32.8,6.6,34.3],dtype = np.float32)
print("Nbytes : ",arr.nbytes)

# que 6
import numpy as np
arr = np.array([21.2,43.4,654.4,45.2,53.7,5.2,9.6,32.8,6.6,34.3],dtype = np.float64)
print("Nbytes : ",arr.nbytes)

# que 7
import numpy as np
arr1 = np.arange(1,50.5,0.5,dtype = np.float32)
arr2 = np.arange(1,50.5,0.5,dtype = np.float64)

print("memory requirement for arr1 : ",arr1.nbytes)
print("memory requirement for arr1 : ",arr2.nbytes)

# que 8
import numpy as np
arr1 = np.array([10.5, 20.75, 30.25, 40.50, 50.90], dtype=np.float32)
arr2 = arr1.astype(np.float64)

print("Data Type Before conversion : ",arr1.dtype)
print("Data Type After conversion : ",arr2.dtype)

# que 9
import numpy as np
arr1 = np.array([10.5, 20.75, 30.25, 40.50, 50.90], dtype=np.float64)
arr2 = arr1.astype(np.float32)

print("Data Type Before conversion : ",arr1.dtype)
print("Data Type After conversion : ",arr2.dtype)

# que 10
import numpy as np
arr = np.array([1.123456789, 2.987654321, 3.456789123, 4.567891234])
arr1 = arr.astype(np.float32)
arr2 = arr.astype(np.float64)

print("original array : ",arr)
print("float32 array : ",arr1)
print("float64 array : ",arr2)

print("item size of arr : ",arr.itemsize)
print("item size of arr1 : ",arr1.itemsize)
print("item size of arr2 : ",arr2.itemsize)

print("bytes of arr : ",arr.nbytes)
print("bytes of arr1 : ",arr1.nbytes)
print("bytes of arr2 : ",arr2.nbytes)
# float32 provides approximately 6-7 significant digits.
# float64 provides approximately 15-16 significant digits.
# float64 uses twice the memory of float32 per element.