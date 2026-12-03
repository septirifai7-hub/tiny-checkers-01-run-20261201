import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
F="abcdefgh"
N=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i//4;f=2*(i%4)+r%2
 for k,(df,dr) in enumerate(((1,1),(-1,1),(1,-1),(-1,-1))):
  a=f+df;b=r+dr
  if 0<=a<8 and 0<=b<8:
   N[i][k]=b*4+a//2
   c=f+2*df;d=r+2*dr
   if 0<=c<8 and 0<=d<8:J[i][k]=d*4+c//2
PM=[]
for i in range(32):
 r=i//4;f=2*(i%4)+r%2
 PM.append(4*r+(1 if 2<=f<=5 else 0))
def D(B,s,i,p,pa,ca,ou):
 f=0
 for k in (range(4) if abs(p)==2 else ((0,1) if s==1 else (2,3))):
  j=J[i][k]
  if j>=0:
   m=N[i][k]
   if B[m]*s<0 and B[j]==0:
    f=1
    C=B[:];C[i]=0;C[m]=0
    q=2*s if abs(p)==1 and j//4==(7 if s==1 else 0) else p
    C[j]=q
    if q!=p:ou.append((pa+(j,),ca+(m,)))
    else:D(C,s,j,q,pa+(j,),ca+(m,),ou)
 if not f and ca:ou.append((pa,ca))
def G(B,s):
 cs=[]
 for i,p in enumerate(B):
  if p*s>0:D(B,s,i,p,(i,),(),cs)
 if cs:return cs
 ms=[]
 for i,p in enumerate(B):
  if p*s>0:
   for k in (range(4) if abs(p)==2 else ((0,1) if s==1 else (2,3))):
    j=N[i][k]
    if j>=0 and B[j]==0:
     q=2*s if abs(p)==1 and j//4==(7 if s==1 else 0) else p
     C=B[:];C[i]=0;C[j]=q
     ms.append(((i,j),()))
 return ms
def Y(B,m,s):
 C=B[:];p=C[m[0][0]];q=p
 for c in m[1]:C[c]=0
 C[m[0][0]]=0
 if abs(p)==1 and m[0][-1]//4==(7 if s==1 else 0):q=2*s
 C[m[0][-1]]=q
 return C
def E(B,s):
 v=0
 for i,p in enumerate(B):
  if p:
   t=PM[i] if p>0 else PM[31-i]
   if abs(p)==2:t-=4*(i//4) if p>0 else 4*((31-i)//4)
   v+=(100+t if abs(p)==1 else 140+t)*(1 if p>0 else -1)
 return v*s
def O(ms,B,s):
 def sc(m):
  v=0
  for c in m[1]:v+=100 if abs(B[c])==1 else 140
  if abs(B[m[0][0]])==1 and m[0][-1]//4==(7 if s==1 else 0):v+=50
  return -v
 return sorted(ms,key=sc)
T={};C=[0];M=20000
class A(Exception):pass
def S(B,s,d,a,b):
 C[0]+=1
 if C[0]>M:raise A
 ms=G(B,s)
 if not ms:return -10000-d
 if d<=0:
  v=E(B,s)
  if d<=-4 or not ms[0][1]:return v
  a=max(a,v)
  for m in O([m for m in ms if m[1]],B,s):
   w=-S(Y(B,m,s),-s,d-1,-b,-a)
   if w>=b:return w
   if w>a:a=w
  return a
 k=(tuple(B),s,d);e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 a0=a;bm=None
 for m in O(ms,B,s):
  w=-S(Y(B,m,s),-s,d-1,-b,-a)
  if w>=b:
   if len(T)<300000:T[k]=(d,w,1,m)
   return w
  if w>a:a=w;bm=m
 if len(T)<300000:T[k]=(d,a,0 if a>a0 else 2,bm)
 return a
def R(B,s):
 ms=G(B,s)
 if len(ms)==1:return ms[0]
 bm=ms[0];C[0]=0
 for d in range(1,13):
  try:
   v=-99999;a=-99999;b2=None
   for m in O(ms,B,s):
    w=-S(Y(B,m,s),-s,d-1,-99999,-a)
    if w>v:v=w;b2=m
    if w>a:a=w
   bm=b2
  except A:break
 return bm
def Q(i):return F[2*(i%4)+(i//4)%2]+str(i//4+1)
def H(g):
 p=g["position"].split();B=[0]*32
 for i,ch in enumerate(p[0]):B[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 s=1 if p[1]=='b' else -1
 m=R(B,s)
 t="".join(Q(x) for x in m[0])
 return t if t in g["legal_moves"] else g["legal_moves"][0]
if __name__=="__main__":
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":H(g)})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
