# que 1
import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
new = np.vstack((arr1,arr2))
print("New Array : \n",new)

# que 2
import numpy as np
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
new = np.hstack((arr1,arr2))
print("New Array : \n",new)

# que 3
import numpy as np
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[6,5,3],[2,6,9]])
new = np.vstack((arr1,arr2))
print("New Array : \n",new)

# que 4
import numpy as np
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[6,5,3],[2,6,9]])
new = np.hstack((arr1,arr2))
print("New Array : \n",new)

# Question 5: Create two compatible 2-D arrays and compare
# the shapes obtained after applying np.vstack() and np.hstack() to them.
# que 5
import numpy as np
arr1 = np.array([[1,2,3],[4,5,6]])
arr2 = np.array([[6,5,3],[2,6,9]])
new_1 = np.vstack((arr1,arr2))
new_2 = np.hstack((arr1,arr2))

print("Verticle : ", new_1)
print("Shape of new_1 : ",new_1.shape)

print("Horizontal : ", new_2)
print("Shape of new_2 : ",new_2.shape)

# que 6
import numpy as np
group1 = np.array([[85, 90, 78],[75, 88, 92],[80, 85, 89]])
group2 = np.array([[90, 95, 88],[70, 82, 80],[88, 91, 94]])

new = np.vstack((group1,group2))
print("New : ",new)

# que 7
import numpy as np
age = np.array([[18],[19],[18],[18],[19]])
marks = np.array([[90],[98],[45],[64],[76]])

new = np.hstack((age,marks))
print("New : ",new)

# que 8
import numpy as np
a1 = np.array([10,20,30])
a2 = np.array([40,50,60])
a3 = np.array([70,80,90])
new = np.vstack((a1,a2,a3))
print("New : ",new)

# que 9
# Question 9: Create three 1-D NumPy arrays and combine them horizontally using np.hstack().
import numpy as np
a1 = np.array([10,20,30])
a2 = np.array([40,50,60])
a3 = np.array([70,80,90])
new = np.hstack((a1,a2,a3))
print("New : ",new)

# que 10
import numpy as np
arr1 = np.array([[1, 2, 3],[4, 5, 6]])
arr2 = np.array([[7, 8, 9],[10, 11, 12]])
new1 = np.hstack((arr1,arr2))
new2 = np.vstack((arr1,arr2))
print("new1 : ",new1)
print("Shape : ",new1.shape)
print("new2 : ",new2)
print("Shape : ",new2.shape)



# Question 10: Write a NumPy program demonstrating the structural difference between vertical 
# stacking using np.vstack() and horizontal stacking using np.hstack(). 
# Display both resulting arrays and their shapes.v   