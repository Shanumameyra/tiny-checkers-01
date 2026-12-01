import json,os
from urllib import request as q,error as e
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
I=[1<<i for i in range(32)]
M=100000
Q=[i//4 for i in range(32)]
R=[(i%4)*2+Q[i]%2 for i in range(32)]
A=[[[],[]]for _ in range(32)]
J=[[[],[]]for _ in range(32)]
for s in range(32):
 r=Q[s];f=R[s]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   t=a*4+(b-a%2)//2
   A[s][dr<0].append(t)
   c,h=r+2*dr,f+2*df
   if 0<=c<8 and 0<=h<8:J[s][dr<0].append((t,c*4+(h-c%2)//2))
K=[A[s][0]+A[s][1]for s in range(32)]
H=[J[s][0]+J[s][1]for s in range(32)]
PM=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,0]
PK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
T={};N=[0]
def P(p):
 s=p.split();b=w=k=0
 for i,ch in enumerate(s[0]):
  v='bBwW'.find(ch)
  if v>=0:
   if v<2:b|=I[i]
   else:w|=I[i]
   if v%2:k|=I[i]
 return b,w,k,s[1]=='w',int(s[2])
def W(p):return"".join(F[R[s]]+str(Q[s]+1)for s in p)
def r(b,w,k,s,f,y,a,c,o,p,g,j,u):
 t=0
 for d,h in j:
  if f>>d&1 and not y>>h&1:
   t=1
   if s:b2=b&~I[d];w2=(w&~I[c])|I[h]
   else:b2=(b&~I[c])|I[h];w2=w&~I[d]
   k2=k&~I[c]&~I[d]
   z=(not g) and Q[h]==(7 if s==0 else 0)
   if z:
    k2|=I[h];u.append((a,h,o|I[d],1,p+(h,)))
   else:
    if g:k2|=I[h]
    r(b2,w2,k2,s,f&~I[d],b2|w2,a,h,o|I[d],p+(h,),g,H[h] if g else J[h][s],u)
 if not t and len(p)>1:u.append((a,c,o,0,p))
def D(b,w,k,s,u):
 f=b if s==0 else w;g=w if s==0 else b;y=b|w;t=f
 while t:
  l=t&-t;v=l.bit_length()-1;t^=l
  r(b,w,k,s,g,y,v,v,0,(v,),k>>v&1,H[v] if k>>v&1 else J[v][s],u)
def G(b,w,k,s):
 u=[];D(b,w,k,s,u)
 if u:return u
 y=b|w;f=b if s==0 else w;t=f
 while t:
  l=t&-t;v=l.bit_length()-1;t^=l
  g=k>>v&1
  for h in(K[v] if g else A[v][s]):
   if not y>>h&1:
    z=(not g) and Q[h]==(7 if s==0 else 0)
    u.append((v,h,0,1 if z else 0,(v,h)))
 return u
def Y(b,w,k,s,m):
 f,t,o,z,_=m
 if s:b2=b&~o;w2=w&~I[f]|I[t]
 else:b2=b&~I[f]|I[t];w2=w&~o
 n=k&~I[f]&~o
 if k>>f&1 or z:n|=I[t]
 return b2,w2,n
def V(b,w,k):
 m=p=n=0;y=b|w
 while y:
  l=y&-y;v=l.bit_length()-1;y^=l;n+=1
  if b>>v&1:
   if k>>v&1:m+=130;p+=PK[v]
   else:m+=100;p+=PM[v]
  elif k>>v&1:m-=130;p-=PK[31-v]
  else:m-=100;p-=PM[31-v]
 return m+p+m*(24-n)//96
def S(b,w,k,s,d,a,B,p,c):
 N[0]+=1
 if c>=40:return 0,None
 A0=a;B0=B
 y=b|(w<<32)|(k<<64)|(s<<96)|(c<<97)
 e=T.get(y)
 if d>0 and e and e[0]>=d:
  v=e[1];f=e[2]
  if f==0:return v,e[3]
  if f==1 and v>a:a=v
  elif f==2 and v<B:B=v
  if a>=B:return v,e[3]
 if d>0:
  m=G(b,w,k,s)
  if not m:return -M+p,None
 else:
  m=[];D(b,w,k,s,m)
  if not m:return (V(b,w,k) if s==0 else -V(b,w,k)),None
 t=e[3] if e else None
 m.sort(key=lambda v:(-v[2].bit_count(),-v[3],v[0]))
 if t:
  for i,v in enumerate(m):
   if v[0]==t[0] and v[1]==t[1] and v[2]==t[2]:m.insert(0,m.pop(i));break
 u=None;v=-10**9;z=a
 for mv in m:
  b2,w2,k2=Y(b,w,k,s,mv)
  x,_=S(b2,w2,k2,1-s,d-1,-B,-z,p+1,0 if mv[2] else c+1)
  x=-x
  if x>v:v=x;u=mv
  if x>z:z=x
  if z>=B:break
 if d<=0:return v,u
 f=2 if v<=A0 else 1 if v>=B0 else 0
 if abs(v)<M-100:T[y]=(d,v,f,u)
 return v,u
def Z(b,w,k,s,c,L):
 if len(L)==1:return L[0]
 m=G(b,w,k,s);d={x[4]:x for x in m};q=[]
 for p in L:
  v=d.get(p)
  if v is None:return L[0]
  q.append(v)
 N[0]=0;u=q[0];i=1
 while N[0]<20000 and i<=40:
  r=u;v=-10**9;a=-10**9
  for mv in q:
   if N[0]>=20000:break
   b2,w2,k2=Y(b,w,k,s,mv)
   x,_=S(b2,w2,k2,1-s,i-1,-10**9,-a,1,0 if mv[2] else c+1)
   x=-x
   if x>v:v=x;r=mv
   if x>a:a=x
  if N[0]<20000:
   u=r
   if v>=M-200:break
  i+=1
 return u[4]
def O(p,y):
 x=q.Request(E+p,data=json.dumps(y).encode())
 try:
  with q.urlopen(x) as r:return json.load(r)
 except e.HTTPError as h:raise SystemExit(p+": HTTP %d"%h.code)
def z(m):return tuple((int(m[i+1])-1)*4+(ord(m[i])-97-(int(m[i+1])-1)%2)//2 for i in range(0,len(m),2))
while True:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,c=P(g["position"]);L=g["legal_moves"]
  if len(L)==1:v=L[0]
  else:v=W(Z(b,w,k,s,c,[z(m)for m in L]))
  g=O("/move",{"game":g["game"],"move":v})
