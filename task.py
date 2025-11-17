import numpy as np
a = np.zeros([3,3])
print(a)

b = np.ones([3,3])
print(b)
a.size
print(a.size)
print(a.shape)
print(a.dtype)

z = np.arange(1,11)
print(z)
v = np.arange(20,41,2)


print("the even numbers are :",v)
s = np.arange(1,37).reshape(6,6)
print(s)

q = np.random.randint(1,51,20)
print(q)
#boolean indexing(q[q%2 != 0])
b = q[q%2 != 0]
print(b)

