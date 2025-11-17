import numpy as np
a = np.array([1,2,3,4])
b = np.array([3,5,6,9])
print(np.vstack(((a,b))))
print(np.hstack(((a,b))))
print("\t")
print("\t")

a = np.array([1,2,3,4,5,6,7,8,9])
print(a)
print(np.split(a,3))
print("\t")
print("\t")

a = np.array([1,2,3])
s = np.array([4,5,6])
print(a)
print(s)
print(np.concatenate((a,s)))
print("\t")
print("\t")

q = np.eye(3)
print(q)
print("\t")
w = np.eye(3)
print(w)
print("\t")
print(np.vstack((q,w)))
print("\t")
print("\t")

a = np.arange(1,21)
print(a)
print(np.split(a,4))
print("\t")
print("\t")


a = np.arange(1,7).reshape(2,3)
b = np.arange(1,7).reshape(2,3)
print(a)
print(b)
print("\t")
print(np.hstack((a,b)))
print("\t")


a = np.arange(1,7).reshape(2,3)
print(a)
print(a.ravel())
print(a.flatten())
print("\t")
print(a.view())
print("\t")
print(a.copy())
# 1.demonstrate deep copy
#2.view &copy
