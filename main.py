import glob, re
w= open(glob.glob('/input/*')[0].replace('in','out'), 'w')
for m in re.split('.+ .+', open(glob.glob('/input/*')[0]).read())[1:]:
 f=1<<m.find('S');v,i=sum(1<<j for j,c in enumerate(m)if c>'#')-f,0
 while f and not f&1<<m.find('E'):f=(f<<m.find('\n',1)|f>> m.find('\n',1)|f<<1|f>>1)&v;v-=f;i+=1
 print(i if f else-1,file=w)
