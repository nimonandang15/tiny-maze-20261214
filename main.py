import re, glob
y= open(glob.glob('/input/*')[0].replace('in','out'),'w')
for s in re.split('.* .*', open(glob.glob('/input/*')[0]).read())[1:]:
 r=1<<s.find('S');a,d=sum(1<<i for i,e in enumerate(s)if e>'#')-r,0
 while r and not r&1<<s.find('E'):r=(r<<s.find('\n',1)|r>> s.find('\n',1)|r<<1|r>>1)&a;a-=r;d+=1
 print(d if r else-1,file=y)
