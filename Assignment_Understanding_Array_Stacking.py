# que 1
import numpy as np
arr1 = np.array([10, 20, 30])
arr2 = np.array([40, 50, 60])
new = np.concatenate((arr1,arr2))
print("New array : ",new)

# que 2
import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
result = np.concatenate((arr1,arr2))
print("Resulting array : ",result)

# que 3
import numpy as np
arr1 = np.array([10,20])
arr2 = np.array([30,40])
arr3 = np.array([50,60])

result = np.concatenate((arr1,arr2,arr3))
print("Resulting array : ",result)

# que 4
import numpy as np
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[5,7,3],[8,3,2]])

result = np.concatenate((arr1,arr2),axis = 0)
print("resulting array : ",result)

# que 5
import numpy as np
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[5,7,3],[8,3,2]])

result = np.concatenate((arr1,arr2),axis = 1)
print("resulting array : ",result)

# que 6
import numpy as np
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[5,7,3],[8,3,2]])

result = np.concatenate((arr1,arr2),axis = 0)
print("resulting array : ",result)
print("Array 1 Shape:", arr1.shape)
print("Array 2 Shape:", arr2.shape)
print("Result Shape:", result.shape)

# que 7
import numpy as np
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[5,7,3],[8,3,2]])

result = np.concatenate((arr1,arr2),axis = 1)
print("resulting array : ",result)
print("Array 1 Shape:", arr1.shape)
print("Array 2 Shape:", arr2.shape)
print("Result Shape:", result.shape)

# que 8
import numpy as np
arr1 = np.array([[1,2,3,4],[4,5,6,7]])
arr2 = np.array([[5,6,7],[7,4,3]])

# result = np.concatenate((arr1,arr2),axis = 0)
# print(result)

# This raises a ValueError because both arrays have
# different numbers of columns.
# For axis=0, the number of columns must be equal.

# que 9
import numpy as np
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[5,7,3],[8,3,2]])

result = np.concatenate((arr1,arr2),axis = None)
print("Result : ",result)

# que 10
import numpy as np
mark1 = np.array([43,65,76])
mark2 = np.array([76,89,87])
mark3 = np.array([76,82,98])

new = np.concatenate((mark1,mark2,mark3))
print("New marks array : ",new)