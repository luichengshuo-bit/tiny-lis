from bisect import*;from glob import*
f,=glob('/input/*')
*a,=map(int,open(f).read().split()[1:])
w=open('/output/'+f[7:-2]+'out','w').write
while a:
 t=[]
 for x in a[1:a[0]+1]:p=bisect_left(t,x);t[p:p+1]=[x]
 w(f'{len(t)}\n');a=a[a[0]+1:]
