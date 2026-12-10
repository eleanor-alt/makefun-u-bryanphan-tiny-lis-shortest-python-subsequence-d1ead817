import os
from bisect import*
f=os.listdir('/input')[0]
g=map(int,open('/input/'+f).read().split())
o=[]
for _ in range(next(g)):
 d=[]
 for x in [next(g)for _ in range(next(g))]:
  j=bisect_left(d,x)
  if j<len(d):d[j]=x
  else:d+=[x]
 o+=str(len(d)),
os.makedirs('/output',0o777,1)
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o))
