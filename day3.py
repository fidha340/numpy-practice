import numpy as np
a = np.arange(1,13)
print(a)
b = a.reshape(3,4)
print(b)
print(b.flatten())
print("\t")

c = np.array([[1,2,3],[4,5,6]])
print(c)
print(c.T) 
print("\t")
v =np.arange(6).reshape(2,3)
print(v)
print(v.T)
print("\t")
print("\t")

import numpy as np
# Step 1: Create an 8×8 array filled with zeros
a = np.zeros((8,8),dtype=int)
print(a)
print()
print()
# Step 2: Use slicing to set alternating elements to 1
a [1::2,::2]=1  # Odd-indexed rows, even-indexed columns
  # Even-indexed rows, odd-indexed columns
a[::2,1::2]=1
print(a)


q =np.arange(30).reshape(6,5)
print(q)
c =q[ : , 3:4]
print(c)
