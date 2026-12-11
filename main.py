import os,bisect
n=os.listdir('/input')[0]
v=[*map(int,open('/input/'+n).read().split())]
f=open('/output/'+n[:-3]+'.out','w')
p=1
while p<len(v):
 d=[];c=v[p];p+=1
 for x in v[p:p+c]:d[(j:=bisect.bisect_left(d,x)):j+1]=[x]
 p+=c;print(len(d),file=f)
