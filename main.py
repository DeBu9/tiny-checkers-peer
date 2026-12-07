import json,os,urllib.request as r
U=os.environ["MAKEFUN_ENV_URL"]
A=0x0101010101010101;H=0x8080808080808080;F=(1<<64)-1;R8=255<<56;R1=255
def h(p,d):
 s,m=((7,A),(9,H),(-9,A),(-7,H))[d];return ((p&~m)<<s)&F if s>0 else (p&~m)>>-s
M=[0]*64;K=[0]*64
for i in range(64):
 a,b=i//8,i%8;M[i]=a*6+(2 if 2<=b<=5 else 0);K[i]=14-abs(2*b-7)-abs(2*a-7)
def J(B,s,p,D,e,q,o):
 k=B[2*s+1]&p;f=B[2-2*s]|B[3-2*s];v=B[0]|B[1]|B[2]|B[3];u=2*s
 for t in D:
  g=h(p,t)
  if g and g&f:
   l=h(g,t)
   if l and not l&v:
    C=B[:]
    C[u+(1 if k else 0)]&=~p
    C[2-u]&=~g;C[3-u]&=~g;n=(not k)and l&(R8,R1)[s];C[u+(1 if n or k else 0)]|=l
    if n:o.append((q+(l.bit_length()-1,),e|g))
    else:
     z=len(o);J(C,s,l,D,e|g,q+(l.bit_length()-1,),o)
     if len(o)==z:o.append((q+(l.bit_length()-1,),e|g))
def G(a,b,c,d,s):
 if s==0:om,ok,em,ek=a,b,c,d
 else:om,ok,em,ek=c,d,a,b
 e=em|ek;p=~(a|b|c|d)&F;D=(0,1) if s==0 else (2,3);n=0;V=(14,18,-18,-14);W=(7,9,-9,-7);Z=((om,D),(ok,(0,1,2,3)))
 for w,z in Z:
  if w:
   for t in z:
    g=h(w,t)&e
    if g:
     l=h(g,t)&p
     if l:n|=(l>>V[t]&w) if V[t]>0 else (l<<-V[t])&F&w
 if n:
  o=[];m=n
  while m:
   g=m&-m;q=g.bit_length()-1;m^=g;J([a,b,c,d],s,g,(0,1,2,3) if ok&g else D,0,(q,),o)
  return o
 o=[]
 for w,z in Z:
  if w:
   for t in z:
    g=h(w,t)&p
    while g:
     j=g&-g;q=j.bit_length()-1;g^=j;o.append(((q-W[t],q),0))
 return o
def Y(a,b,c,d,s,f,t,e):
 g=1<<f;j=1<<t
 if s==0:
  a&=~g;c&=~e;d&=~e
  if b&g:b&=~g;b|=j
  elif j&R8:b|=j
  else:a|=j
 else:
  c&=~g;a&=~e;b&=~e
  if d&g:d&=~g;d|=j
  elif j&R1:d|=j
  else:c|=j
 return a,b,c,d
def E(a,b,c,d,s):
 t=0
 for m,v,P,w in ((a,100,M,1),(b,135,K,1),(c,100,M,-1),(d,135,K,-1)):
  while m:
   g=m&-m;i=g.bit_length()-1;t+=w*(v+P[i if w>0 else 63-i]);m^=g
 return t*(1-2*s)
class X(Exception):pass
N=[0];L=[20000];T={};KL=[[(0,0),(0,0)] for _ in range(64)];HS=[0]*4096
def S(a,b,c,d,s,g,x,be,y):
 N[0]+=1
 if N[0]>L[0]:raise X
 m=G(a,b,c,d,s)
 if not m:return -10000+y
 if g<=0:
  v=E(a,b,c,d,s)
  if v>=be:return be
  if v>x:x=v
  for q,e in m:
   if e:
    v=-S(*Y(a,b,c,d,s,q[0],q[-1],e),1-s,-1,-be,-x,y+1)
    if v>=be:return be
    if v>x:x=v
  return x
 k=(a,b,c,d,s);e=T.get(k);u=None
 if e and e[0]>=g:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=x:return e[2]
  u=e[3]
 ek=d if s==0 else b
 m.sort(key=lambda v:(0,) if v[0]==u else (1,) if (v[0][0],v[0][-1])in KL[y] else (2,-(v[1].bit_count()*100+(v[1]&ek).bit_count()*35),-HS[v[0][0]*64+v[0][-1]]))
 o=x;bv=-10**9;bw=m[0][0]
 for j,(q,e) in enumerate(m):
  z=Y(a,b,c,d,s,q[0],q[-1],e);v=-S(*z,1-s,g-1,-be if j<1 else -x-1,-x,y+1)
  if j and x<v<be:v=-S(*z,1-s,g-1,-be,-x,y+1)
  if v>bv:bv=v;bw=q
  if v>x:x=v
  if x>=be:
   T[k]=(g,1,be,bw)
   if not e:
    w=KL[y];w[1]=w[0];w[0]=(q[0],q[-1]);HS[q[0]*64+q[-1]]+=g*g
   return be
 T[k]=(g,0 if o<bv<be else 1 if bv>=be else 2,bv,bw);return bv
def P(p,bo):
 q=r.Request(U+p,json.dumps(bo).encode(),{"content-type":"application/json"})
 try:
  with r.urlopen(q) as z:return json.load(z)
 except:raise
def n(i):return chr(97+i%8)+str(i//8+1)
def ch(pos,legal):
 T.clear();KL[:]=[[(0,0)]*2 for _ in range(64)];HS[:]=[0]*4096
 q=pos.split();B=[0,0,0,0]
 for i,e in enumerate(q[0]):
  k=".bBwW".find(e)
  if k:B[k-1]|=1<<(i*2+(i//4)%2)
 a,b,c,d=B;s=q[1]!='b'
 if len(legal)==1:return legal[0]
 pc=(a|b|c|d).bit_count();L[0]=(9000,16000,22000)[(pc>10)+(pc>16)]
 rm=[(q,e,''.join(n(i) for i in q)) for q,e in G(a,b,c,d,s)];best=rm[0][2];N[0]=0
 for g in range(1,13):
  try:
   x=-10**9;cb=best
   for q,e,st in rm:
    v=-S(*Y(a,b,c,d,s,q[0],q[-1],e),1-s,g-1,-10**9,-x,1)
    if v>x:x=v;cb=st
   best=cb
  except X:break
 return best if best in legal else legal[0]
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:mv=ch(g["position"],g["legal_moves"])
  except Exception:mv=max(g["legal_moves"],key=len)
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})
print(g.get('wins'),g.get('draws'),g.get('losses'))
