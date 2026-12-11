import os
from bisect import*
g=os.environ.get
I=g('MAKEFUN_INPUT_DIR','/input');O=g('MAKEFUN_OUTPUT_DIR','/output')
i=os.listdir(I)[0]
t=map(int,open(I+'/'+i).read().split());o=[]
for _ in range(next(t)):
 d=[]
 for _ in range(next(t)):
  x=next(t);j=bisect_left(d,x);d[j:j+1]=[x]
 o+=str(len(d)),
open(O+'/'+i[:-3]+'.out','w').write('\n'.join(o))
