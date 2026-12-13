from bisect import*
a=[*map(int,open(0).read().split())];i=1;o=[]
while i<len(a):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  j=bisect_left(t,x);t[j:j+1]=[x]
 i+=n;o+=len(t),
print(*o,sep='\n')