import json,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
R=[s>>2 for s in range(32)]
C=[(s&3)*2+(s>>2&1) for s in range(32)]
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r,c=R[s]+a,C[s]+b
  if 0<=r<8 and 0<=c<8:S[s][d]=r*4+c//2
  r+=a;c+=b
  if 0<=r<8 and 0<=c<8:J[s][d]=r*4+c//2
D=((0,1),range(4),(2,3),range(4))
A=[0,0,2,4,7,11,16,0]
TT={};KI={};HI={}
N=[0];B=[0];AB=[0]
def rc(b,c,p,sd,pa,ca,o):
 n=0
 for d in D[p-1]:
  m=S[c][d];l=J[c][d]
  if l<0 or b[l]:continue
  q=b[m]
  if q and (q<3)!=(sd==0):
   n=1;b[m]=0
   if p%2 and R[l]==7-7*sd:o.append((pa+(l,),ca+(m,),1))
   else:rc(b,l,p,sd,pa+(l,),ca+(m,),o)
   b[m]=q
 if not n and ca:o.append((pa,ca,0))
def gen(b,sd):
 o=[];w=[]
 for s,p in enumerate(b):
  if p and (p<3)==(sd==0):
   b[s]=0;rc(b,s,p,sd,(s,),(),o);b[s]=p
   if not o:
    for d in D[p-1]:
     t=S[s][d]
     if t>=0 and not b[t]:w.append(((s,t),(),1 if p%2 and R[t]==7-7*sd else 0))
 return o or w
def hc(b,sd):
 c=0
 for s,p in enumerate(b):
  if p and (p<3)==(sd==0):
   for d in D[p-1]:
    t=S[s][d]
    if t<0:continue
    if b[t]:
     if (b[t]<3)!=(sd==0):
      l=J[s][d]
      if l>=0 and not b[l]:return 2
    else:c=1
 return c
def ev(b,sd):
 s=0;n=0
 for q,x in enumerate(b):
  if x:
   n+=1;r=R[q];f=C[q]
   if x>2:r=7-r;f=7-f
   if x%2:v=100+A[r]+(3 if 1<r<6 and 1<f<6 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
   else:v=200+3*(min(f,7-f)+min(r,7-r))-6
   s+=v if x<3 else -v
 s+=s*(24-n)//96
 return s if sd==0 else -s
def sr(b,sd,q,ply,gp,d,al,be):
 N[0]+=1
 if AB[0] or N[0]>=B[0]:AB[0]=1;return 0
 if q>=40:return 0
 h=hc(b,sd)
 if not h:return -100000+ply
 if gp+ply>=400:return 0
 if d<=0 and h<2:return ev(b,sd)
 d=max(d,0)
 k=bytes(b)+bytes((sd,q));e=TT.get(k);tt=None
 if e and e[0]>=d:
  if e[2]==1:return e[1]
  if e[2]==2 and e[1]>=be:return e[1]
  if e[2]==3 and e[1]<=al:return e[1]
  tt=e[3]
 ms=gen(b,sd)
 def ok(m):
  v=10**7*(m==tt)
  for c in m[1]:v+=300 if b[c]%2==0 else 100
  v+=50*m[2]
  kl=KI.get(ply)
  if kl and m in kl:v+=1000-100*kl.index(m)
  v+=HI.get((sd,m[0][0],m[0][-1]),0)
  return -v
 ms.sort(key=ok)
 bs=-100001;bm=ms[0];a0=al
 for i,m in enumerate(ms):
  pa,ca,cr=m;f=pa[0];t=pa[-1];pc=b[f];sv=[b[c] for c in ca]
  for c in ca:b[c]=0
  b[f]=0;b[t]=pc+1 if cr else pc
  nq=0 if ca else q+1
  if i==0:sc=-sr(b,sd^1,nq,ply+1,gp,d-1,-be,-al)
  else:
   rd=d-2 if i>=3 and d>=3 and not ca and not cr else d-1
   sc=-sr(b,sd^1,nq,ply+1,gp,rd,-al-1,-al)
   if sc>al:sc=-sr(b,sd^1,nq,ply+1,gp,d-1,-be,-al)
  b[t]=0;b[f]=pc
  for c,v in zip(ca,sv):b[c]=v
  if AB[0]:return 0
  if sc>bs:bs=sc;bm=m
  if sc>al:al=sc
  if al>=be:
   if not ca and not cr:
    kl=KI.setdefault(ply,[])
    if m not in kl:
     kl.insert(0,m);del kl[2:]
    HI[(sd,f,t)]=HI.get((sd,f,t),0)+d*d
   break
 TT[k]=(d,bs,3 if bs<=a0 else 2 if bs>=be else 1,bm)
 return bs
def root(b,sd,q,gp):
 ms=gen(b,sd)
 if len(ms)==1:return ms[0]
 pc=sum(1 for x in b if x);e0=ev(b,sd);bd=10000+(3000 if ms[0][1] else 0)
 if pc<=10:bd=12000
 if abs(e0)>200:bd=10000
 if abs(e0)<40 and pc<=8:bd=2500
 B[0]=bd;N[0]=0;AB[0]=0;bst=ms[0]
 for d in range(1,13):
  al=-100001;cur=None
  for m in ms:
   pa,ca,cr=m;f=pa[0];t=pa[-1];pc=b[f];sv=[b[c] for c in ca]
   for c in ca:b[c]=0
   b[f]=0;b[t]=pc+1 if cr else pc
   sc=-sr(b,sd^1,0 if ca else q+1,1,gp,d-1,-100001,-al)
   b[t]=0;b[f]=pc
   for c,v in zip(ca,sv):b[c]=v
   if AB[0]:break
   if sc>al:al=sc;cur=m
  if AB[0]:break
  if cur:bst=cur
  if al>99900:break
 return bst
def post(p,y):
 r=u.Request(U+p,data=json.dumps(y).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:sys.exit(9)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();b=[".bBwW".index(c) for c in z[0]]
  m=root(b,0 if z[1]=="b" else 1,int(z[2]),g["plies"])
  g=post("/move",{"game":g["game"],"move":"".join(chr(97+C[s])+str(R[s]+1) for s in m[0])})
