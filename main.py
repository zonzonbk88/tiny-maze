import glob
t=iter(open(f:=glob.glob('/input/*')[0]).read().split()[1:])
w=open(f.replace('in','out'),'w')
for r in t:
 c=int(next(t))+1;g='#'.join(map(next,[t]*int(r)));O={n for n,s in enumerate(g)if s>'#'};d,q=0,{g.find('S')}
 while q and{e:=g.find('E')}-q:q={n+s for s in(1,-1,c,-c)for n in q}&O;O-=q;d+=1
 print(d*(e in q)or-1,file=w)