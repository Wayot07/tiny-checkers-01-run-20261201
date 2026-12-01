import json,os
from urllib.request import Request,urlopen
F="abcdefgh"
def N(i,d,k):
 r=i//4;f=(i%4)*2+(r&1);x=r+(1 if d<2 else -1)*k;y=f+(-1 if d%2==0 else 1)*k
 return x*4+(y>>1) if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1
S=[[N(i,d,1)for d in range(4)]for i in range(32)]
J=[[N(i,d,2)for d in range(4)]for i in range(32)]
D=((0,1),(0,1,2,3),(2,3),(0,1,2,3))
V=(0,100,200,100,200)
T=(100,108,104,108,100,100,100,100,102,105,105,102,105,108,108,105,109,112,112,109,114,117,117,114,120,120,120,120,100,100,100,100,194,200,203,197,200,206,203,197,200,206,209,203,206,212,209,203,203,209,212,206,203,209,206,200,197,203,206,200,197,203,200,194)
def j(b,s,i,p,c,o):
 q=b[i];m=0
 for d in D[q-1]:
  n=S[i][d]
  if n<0:continue
  x=b[n]
  if x and x//3!=s:
   t=J[i][d]
   if t>=0 and b[t]==0:
    if(q==1 and t>27)or(q==3 and t<4):o.append((tuple(p+[t]),tuple(c+[n])));m=1;continue
    b[i]=0;b[n]=0;b[t]=q;j(b,s,t,p+[t],c+[n],o);b[i]=q;b[n]=x;b[t]=0;m=1
 if not m and c:o.append((tuple(p),tuple(c)))
def C(b,s):
 for i in range(32):
  p=b[i]
  if p and p//3==s:
   for d in D[p-1]:
    n=S[i][d]
    if n>=0:
     x=b[n]
     if x and x//3!=s and J[i][d]>=0 and b[J[i][d]]==0:return 1
 return 0
def G(b,s):
 a=[];q=[]
 for i in range(32):
  p=b[i]
  if p and p//3==s:
   c=0
   for d in D[p-1]:
    n=S[i][d]
    if n>=0:
     x=b[n]
     if x and x//3!=s and J[i][d]>=0 and b[J[i][d]]==0:c=1;break
   if c:j(b,s,i,[i],[],a)
   elif not a:
    for d in D[p-1]:
     n=S[i][d]
     if n>=0 and b[n]==0:q.append(((i,n),()))
 return a if a else q
def W(b,m):
 p=m[0];n=b[:];q=n[p[0]];n[p[0]]=0
 for c in m[1]:n[c]=0
 if q==1 and p[-1]>27:q=2
 elif q==3 and p[-1]<4:q=4
 n[p[-1]]=q;return n
def E(b,s):
 c=0;n=0
 for i in range(32):
  p=b[i]
  if p:c+=(0,T[i],T[32+i],-T[31-i],-T[63-i])[p];n+=1
 c+=c*(24-n)//96
 return c if s==0 else -c
class X(Exception):pass
class R:
 def __init__(self):self.l=10000;self.n=0;self.t={};self.k=[[0,0]for _ in range(128)];self.h={}
 def s(self,b,s,d,a,e,y,z):
  self.n+=1
  if self.n>self.l:raise X
  if z>=40:return 0
  if d<=0 and not C(b,s):return E(b,s)
  k=(bytes(b),s);v=self.t.get(k)
  if v and v[0]>=d:
   c,f=v[1],v[2]
   if f==0:return c
   if f==1 and c>=e:return c
   if f==2 and c<=a:return c
  m=G(b,s)
  if not m:return -100000+y
  p=bool(m[0][1]);w=v[3]if v else None
  x,y2=self.k[y]if y<128 else(0,0)
  h=self.h
  def o(t):
   r=0;q=t[0]
   if t==w:r+=100000
   if t==x:r+=5000
   elif t==y2:r+=4000
   for u in t[1]:r+=V[b[u]]
   u=b[q[0]]
   if(u==1 and q[-1]>27)or(u==3 and q[-1]<4):r+=60
   elif not t[1]:r+=h.get((q[0],q[-1]),0)
   return -r
  m.sort(key=o)
  B=-1e9;g=m[0];f=a
  for idx,t in enumerate(m):
   n=W(b,t);z2=0 if t[1] else z+1
   if idx==0:c=-self.s(n,1-s,d-1,-e,-f,y+1,z2)
   else:
    r=1 if d>=3 and not p and idx>=3 else 0
    c=-self.s(n,1-s,d-1-r,-f-1,-f,y+1,z2)
    if c>f:c=-self.s(n,1-s,d-1,-e,-f,y+1,z2)
   if c>B:B=c;g=t
   if B>f:f=B
   if f>=e:
    if not t[1] and y<128:
     K=self.k[y]
     if t!=K[0]:K[1]=K[0];K[0]=t
     self.h[(t[0][0],t[0][-1])]=self.h.get((t[0][0],t[0][-1]),0)+d*d
    break
  self.t[k]=(d,B,2 if B<=a else 1 if B>=e else 0,g)
  return B
 def r(self,b,s,z):
  m=G(b,s)
  if len(m)==1:return m[0]
  n=32-b.count(0);v=abs(E(b,s));l=10000
  if m[0][1]:l+=3000
  if n<=10:l=12000
  elif v>200:l=10000
  if v<40 and n<=8:l=2500
  self.l=l;self.n=0
  if len(self.t)>300000:self.t.clear()
  B=m[0]
  for d in range(1,13):
   try:
    q=[]
    for t in m:
     u=W(b,t);q.append((-self.s(u,1-s,d-1,-1e9,1e9,1,0 if t[1] else z+1),t))
    q.sort(key=lambda t:-t[0]);B=q[0][1];m=[t for _,t in q]
   except X:break
  return B
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urlopen(r)as x:return json.load(x)
O=R()
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t,n,z=g["position"].split();b=[".bBwW".index(c)for c in t];s=0 if n=="b" else 1;z=int(z)
  m=O.r(b,s,z)
  g=P("/move",{"game":g["game"],"move":"".join(F[(i%4)*2+(i//4&1)]+str(i//4+1)for i in m[0])})
