import numpy as np
a = np.random.randint(1,100,100)
print(a)
print("\t")
print("\t")

a=np.arange(10)
print(a)
print(np.sum(a))
print(np.mean(a))
print(np.std(a))
print("\t")
print("\t")

a=np.random.randint(1,21,5)
print(a)
print("\t")
print("\t")

a=np.random.randint(1,26,25)
print(a.reshape(5,5))
print("mean:",a.mean())
print("standard DV:",a.std())
print("\t")
print("\t")

a = np.random.rand((16)).reshape((4,4))
print(a)
print("\t")
print("\t")

a = np.arange(1,10).reshape(3,3)
print(a)
b= np.arange(1,10).reshape(3,3)
print(b)
print(np.multiply(a,b))

print("\t")
print("\t")
a = np.random.randint(0,10,100)
print(a)
b= np.bincount(a).argmax()
print(b)
#np.bincount(a) counts occurrences of each value.
#.argmax() returns the index of the maximum count,
#  which corresponds to the most frequent value.