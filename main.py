import os
M=lambda x:((s:=sorted(x))[len(s)//2]+s[len(s)-1>>1])/2
def C(t,v):
 s=sorted(v);h=max([s[i]for i in range(len(s)-1)if s[i+1]>2.6*s[i]and len(s)-i>5]+[0]);A=[p for p in zip(t,v)if p[1]>h];T=[p[0]for p in A];Y=[p[1]for p in A];n=len(A)
 if n<15 or T[-1]-T[0]<14:return 4,-1
 A=[p for i,p in enumerate(A)if p[1]<=3*M([q[1]for q in A[max(0,i-3):i+4]])];T=[p[0]for p in A];Y=[p[1]for p in A];n=len(A);e=T[0];b=[];S=[];i=0
 while i<n:
  k=int((T[i]-e)//3);j=i
  while j<n and T[j]<e+3*k+3:j+=1
  b.append(e+3*k+1.5);S.append(M(Y[i:j]));i=j
 N=len(S);W=S[:];S=[M(S[i-1:i+2])if 0<i<N-1 else S[i]for i in range(N)];o=sorted(S[:12])[3];P=max(W);z=M(S[-4:]);q=P-o
 if P<=o*1.18:return 3,-1
 d=next((i for i in range(4,N)if M(S[i:i+3])>o*1.12),0);L=z if z>o*1.12 else P;bl=sorted(S[max(0,d-12):d])[(d-max(0,d-12))//4]if d>=3 else o;D=L-bl
 lo=max(1,d-12);hi=min(N-1,d+13);PB=[0];PS=[0];PBS=[0];PB2=[0]
 for k in range(N):PB.append(PB[-1]+b[k]);PS.append(PS[-1]+S[k]);PBS.append(PBS[-1]+b[k]*S[k]);PB2.append(PB2[-1]+b[k]*b[k])
 def F(c,x):
  m=hi-c;sx=PB[hi]-PB[c];sy=PS[hi]-PS[c];sl=(m*(PBS[hi]-PBS[c])-sx*sy)/max(1e-9,m*(PB2[hi]-PB2[c])-sx*sx);return sy/m+sl*(x-sx/m)
 bc=min(range(lo+2,hi),key=lambda c:sum(min(abs(S[k]-(M(S[lo:c])if k<c else F(c,b[k]))),o*.35)for k in range(lo,hi)))
 st=max(S[i+1]-S[i]for i in range(max(0,d-1),min(N-1,d+3)))>.3*D
 if st:
  i=next((i for i in range(d,N)if S[i]>bl+.55*D),N-1);on=b[i];j=next((k for k in range(n-1)if T[k]>=b[i]-6),n-1)
  while j<n-1:
   if Y[j]>bl+.65*D and Y[j+1]>bl+.65*D:on=T[j];break
   j+=1
 else:
  on=b[d]-1.5;j=next((k for k in range(n)if T[k]>=b[bc]-9),n)
  while j<n:
   if Y[j]>bl+.03*D and M(Y[j:j+7])>bl+.1*D and T[min(j+6,n-1)]-T[j]<14 and M(Y[j+7:j+12]or Y[j:j+7])>bl+.08*D:on=T[j];break
   j+=1
 H=o+.5*q;X=[];i=n-1
 while i>=0 and(not X or T[X[-1]]-T[i]<=4):X+=[i]*(Y[i]>H);i-=1
 if 2<=len(X)<=5 and T[-1]-T[X[-1]]<14 and Y[-1]>H and Y[-1]>=max(Y[i]for i in X)*.85 and not any(S[i]>H and S[i+1]>H for i in range(N-6)):return 4,-1
 K=W.index(P);rec=sum(1 for i in range(N)if abs(i-K)>7 and S[i]>H)
 if P>o*1.3 and P>z*1.35 and z<o+.6*q and rec==0 and K<=N-4 and S[K]>o*1.25:
  bl2=max(S[:max(1,K-2)]);j=next((k for k in range(n)if T[k]>=b[K]-6),n);ons=b[K]-1.5
  while j<n:
   if Y[j]>bl2+.19*(P-bl2):ons=(T[j-1]+T[j])/2 if j else T[j];break
   j+=1
  return 2,ons
 if z<=o*1.16 and max(S[i+2]-S[i]for i in range(N-2))<o*.08:return 3,-1
 if z<=max(S[:d+3])*1.15 and any(S[i]<=o+.2*(z-o)and S[i+1]<=o+.2*(z-o)for i in range(d+2,N-1)):return 3,-1
 s0=min(bc+3,N-2);m=N-s0;sx=PB[N]-PB[s0];sy=PS[N]-PS[s0];sl2=(m*(PBS[N]-PBS[s0])-sx*sy)/max(1e-9,m*(PB2[N]-PB2[s0])-sx*sx);r=sl2*(b[-1]-b[s0])
 if (r>o*.28 or sl2>o*.0046 and r>.2*(L-o))and z>M(S[s0:s0+3]or[z])*1.05:return 0,on
 return 1,on
f=os.listdir("/input")[0];t,v=eval(open("/input/"+f).read()).values();l,on=C(t,v);open("/output/"+f[:-3]+".out","w").write(f'{{"label":"{"sustained_rise step_stable spike_recovery no_change insufficient_data".split()[l]}","onset_time":{on if on>=0 else "null"}}}')
