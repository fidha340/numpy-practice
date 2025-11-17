import numpy as np



# a = np.random.randint(1,25,25)
# z = a.reshape(5,5)
# print(z)
# print(a.mean())
# print(np.median(a))
# print(np.std(a))
# print( "sum : ", a.sum())



# # q = np.random.randint(1,21,5)
# # print(q)

# w = np.eye(5)
# print(w)
# a = np.arange(6).reshape(2,3)
# b = np.arange(6).reshape(2,3)
# print(a)
# print(b)
# print(np.hstack((a,b)))
# a = np.array([1,2,3,4,5,6,7,8,9])
# b= np.array([4,5,6])
# print(a.view())
# print(a.copy())
# print(np.split(a,3))
 
import sys
import numpy as np
a=list(range(1000))
b = np.arange(1000)
print(sys.getsizeof(a))
print(b.nbytes)

a=np.random.randint(1,101,16).reshape(4,4)
print(a)
b = (a-np.min(a))/(np.max(a)-np.min(a))
print(b)
