import os,bisect
f=os.listdir('/input')[0]
o=open('/output/'+f[:-2]+'out','w')
for l in[*open('/input/'+f)][2::2]:
 s=[]
 for x in map(int,l.split()):i=bisect.bisect_left(s,x);s[i:i+1]=x,
 print(len(s),file=o)
