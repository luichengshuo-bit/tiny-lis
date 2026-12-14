from bisect import*;from glob import*
f,=glob('/input/*')
*a,=map(int,open(f).read().split()[1:])
w=open('/output'+f[6:-2]+'out','w').write
while a:
 n,*a=a;t=[]
 for x in a[:n]:p=bisect_left(t,x);t[p:p+1]=x,
 w(f'{len(t)}\n');a=a[n:]
