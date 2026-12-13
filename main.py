import os,glob
def f(t):
 a=(open(t).read().split()or[0])[::-1];o=[];I=lambda:int(a.pop())
 for _ in[0]*I():
  R,W=I(),I()+1;s='#'.join(a.pop()for _ in[0]*R);p={i for i,c in enumerate(s)if c!='#'};j=s.index;b=j('E');x={j('S')};d=0
  while x and{b}-x:x=p&{y+e for y in x for e in(1,-1,W,-W)};p-=x;d+=1
  o+=f'{d*(b in x)or-1}',
 return'\n'.join(o)
g=os.getenv;p=glob.glob(g('MAKEFUN_INPUT_DIR','/input')+'/*.in');o=g('MAKEFUN_OUTPUT_DIR','/output')
if p:os.makedirs(o,exist_ok=1)
for x in p or[0]:open(o+x[x.rfind('/'):-2]+'out'if p else 1,'w').write(f(x)+'\n'*bool(p))