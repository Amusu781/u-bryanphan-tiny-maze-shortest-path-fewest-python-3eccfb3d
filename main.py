from os import*;del open
e=getenv;I=e('MAKEFUN_INPUT_DIR','/input');O=e('MAKEFUN_OUTPUT_DIR','/output');makedirs(O,exist_ok=1);f=listdir(I)[0];a=open(I+'/'+f).read().split();p=1;o=open(O+'/'+f[:-2]+'out','w')
for _ in[0]*int(a[0]):
 R,W=map(int,a[p:p+2]);W+=1;p+=2;g='#'.join(a[p:p+R])+'#'*W;p+=R;v=f={g.find('S')};E=g.find('E');d=0
 while f and E not in f:f={x+s for x in f for s in(1,-1,W,-W)if g[x+s]!='#'}-v;v|=f;d+=1
 print([d,-1][not f],file=o)