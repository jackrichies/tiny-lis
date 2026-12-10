from bisect import*
import os
i=os.listdir('/input')[0]
d=map(int,open('/input/'+i).read().split())
w=open('/output/'+i[:-2]+'out','w').write
for _ in range(next(d)):
 s=[]
 for _ in range(next(d)):j=bisect_left(s,v:=next(d));s[j:j+1]=v,
 w(f'{len(s)}\n')