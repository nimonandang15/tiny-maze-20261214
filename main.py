import os,re
o='';n=os.listdir('/input')[0]
for b in re.split('.* .*',open('/input/'+n).read())[1:]:
 w=b.index('\n',1);g='#'*w+b.replace('\n','#')+'#'*w;f=s={g.index('S')};d=0;e=g.index('E')
 while f and e not in s:
  f={y for x in f for k in(1,-1,w,-w)if g[y:=x+k]>'#'and y not in s};s|=f;d+=1
 o+=f'{d*(e in s)or-1}\n'
open(f'/output/{n[:-2]}out','w').write(o)