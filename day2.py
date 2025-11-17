import numpy as np
a = np.arange(1,11).reshape(2,5)
print(a)
print(a[0:1])
print(a.max())
print(a.min())

import numpy as np
a = np.arange(1,21)
print(a)
print(a[0:5])
b = np.eye(4)
print(b)
c = np.diag(b)
print(c)
d = np.array([-1,-2,-3,1,2,3,4])
print(d)
d[d<0]=0
print(d)

w =np.random.randint(1,51,25)
print(w)
p = w.reshape(5,5)
print(p)
p[p>25]=99
print(p)
print("\t")



x = np.ones((10,10))
print(x)
print("\t")
x[1:-1,1:-1]=0
print(x)