import json,os,sys,urllib.request as r
U=os.environ["MAKEFUN_ENV_URL"]
R=[i//4 for i in range(32)]
C=[(i%4)*2+(i//4)%2 for i in range(32)]
def I(r,f):return r*4+(f-(r&1))//2
ST=[[] for _ in range(32)];JM=[[] for _ in range(32)]
for i in range(32):
 a,b=R[i],C[i]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  c,d=a+dr,b+df
  if 0<=c<8 and 0<=d<8 and(c+d)%2==0:ST[i].append((I(c,d),dr))
  c,d=a+2*dr,b+2*df
  if 0<=c<8 and 0<=d<8 and(c+d)%2==0:JM[i].append((I(a+dr,b+df),I(c,d),dr))
V=[0,100,135,100,135]
def J(b,i,h,s):
 q=b[i];o=[];k=q==2 or q==4;w=1 if s==0 else -1
 for x,t,dr in JM[i]:
  if(k or dr==w)and b[x] and(b[x]<3)!=(s==0)and b[t]==0:
   n=b[:];n[i]=0;n[x]=0
   c=(q==1 and R[t]==7)or(q==3 and R[t]==0)
   n[t]=q+1 if c else q
   if c:o.append(h+(t,))
   else:
    z=J(n,t,h+(t,),s);o+=z if z else[h+(t,)]
 return o
def G(b,s,c=False):
 m=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s==0):m+=J(b,i,(i,),s)
 if m or c:return m
 for i,p in enumerate(b):
  if p and(p<3)==(s==0):
   k=p==2 or p==4;w=1 if s==0 else -1
   for t,dr in ST[i]:
    if b[t]==0 and(k or dr==w):m.append((i,t))
 return m
def A(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(R[z]-R[a])==2:n[I((R[a]+R[z])//2,(C[a]+C[z])//2)]=0
 if(p==1 and R[m[-1]]==7)or(p==3 and R[m[-1]]==0):p+=1
 n[m[-1]]=p;return n
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   v=V[p]
   if p==1:v+=R[i]*6+(2 if 2<=C[i]<=5 else 0)
   elif p==3:v+=(7-R[i])*6+(2 if 2<=C[i]<=5 else 0)
   else:v+=14-abs(2*C[i]-7)-abs(2*R[i]-7)
   t+=v if p<3 else -v
 return t if s==0 else -t
class X(Exception):pass
N=[0];L=[12000];T={}
def Q(b,s,a,be,y):
 N[0]+=1
 if N[0]>L[0]:raise X
 m=G(b,s)
 if not m:return -10000+y
 v=E(b,s)
 if v>=be:return be
 if v>a:a=v
 for w in m:
  if abs(R[w[1]]-R[w[0]])!=2:continue
  v=-Q(A(b,w),1-s,-be,-a,y+1)
  if v>=be:return be
  if v>a:a=v
 return a
def S(b,s,d,a,be,y):
 N[0]+=1
 if N[0]>L[0]:raise X
 m=G(b,s)
 if not m:return -10000+y
 if d<=0:return Q(b,s,a,be,y)
 k=(bytes(b),s);e=T.get(k);bm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
  bm=e[3]
 if bm and bm in m:m.remove(bm);m.insert(0,bm)
 m.sort(key=lambda w:0 if abs(R[w[1]]-R[w[0]])==2 else 1)
 o=a;bv=-10**9;bw=m[0]
 for j,w in enumerate(m):
  v=-S(A(b,w),1-s,d-1,-be,-a,y+1)if j<1 else -S(A(b,w),1-s,d-1,-a-1,-a,y+1)
  if j and a<v<be:v=-S(A(b,w),1-s,d-1,-be,-a,y+1)
  if v>bv:bv=v;bw=w
  if v>a:a=v
  if a>=be:
   T[k]=(d,1,be,bw);return be
 T[k]=(d,0 if o<bv<be else 1 if bv>=be else 2,bv,bw);return bv
def P(p,bo):
 q=r.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with r.urlopen(q) as z:return json.load(z)
 except Exception as e:sys.exit(e)
def sq(n):return I(int(n[1])-1,ord(n[0])-97)
def gr(pos,legal):
 b=[".bBwW".find(c) for c in pos.split()[0]]
 def rk(mv):
  pa=[sq(mv[i:i+2]) for i in range(0,len(mv),2)];pc=b[pa[0]]
  j=len(pa)-1 if abs(R[pa[1]]-R[pa[0]])==2 else 0
  cr=pc==1 and R[pa[-1]]==7 or pc==3 and R[pa[-1]]==0
  return(-j,not cr,pc>2)
 return min(legal,key=rk)
def ch(pos,legal):
 T.clear();q=pos.split()
 b=[".bBwW".find(c) for c in q[0]];s=0 if q[1]=='b' else 1
 if len(legal)==1:return legal[0]
 pc=sum(1 for p in b if p);L[0]=9000 if pc>16 else 16000 if pc>10 else 22000
 rm=[]
 for mv in legal:rm.append((mv,tuple(sq(mv[i:i+2])for i in range(0,len(mv),2))))
 best=rm[0][0];N[0]=0
 for d in range(1,13):
  try:
   a=-10**9;cb=best
   for mv,pa in rm:
    v=-S(A(b,pa),1-s,d-1,-10**9,-a,1)
    if v>a:a=v;cb=mv
   best=cb
  except X:break
 return best
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:mv=ch(g["position"],g["legal_moves"])
  except Exception as e:print("cf",repr(e),file=sys.stderr);mv=gr(g["position"],g["legal_moves"])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})
 print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
print(g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
