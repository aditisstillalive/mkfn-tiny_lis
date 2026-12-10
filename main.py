import bisect,glob
path,=glob.glob('/input/*')
out=open('/output'+path[6:-2]+'out','w')
for line in list(open(path))[2::2]:
 a=[]
 for n in map(int,line.split()):i=bisect.bisect(a,n-1);a[i:i+1]=n,
 print(len(a),file=out)