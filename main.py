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
  i=next((i for i in range(max(d,bc-2),N)if S[i]>bl+.55*D),N-1);on=b[i];j=next((k for k in range(n-1)if T[k]>=b[i]-6),n-1)
  while j<n-1:
   if Y[j]>bl+.35*D and M(Y[j:j+5])>bl+.5*D and S[min(sum(1 for x in b if x<T[j]),N-1)]>max(bl+.65*D,max(S[:max(1,bc-2)])+.05*D):on=b[bc]-1 if T[j]<b[bc]-4.5 else T[j]-1.5;break
   j+=1
 else:
  ii=next((i for i in range(N-5)if min(S[i:i+6])>bl+max(.03*D,(max(S[:max(1,d)])-o)*.9 if d<12 else min(.12*D,(max(S[:max(1,d)])-o)*.9))),N-1)
  on=b[d]-1.5;j=next((k for k in range(n)if T[k]>=b[ii]-9),n)
  while j<n:
   if Y[j]>bl+.03*D and M(Y[j:j+5])>bl+.06*D and T[min(j+4,n-1)]-T[j]<12 and M(Y[j+5:j+10]or Y[j:j+5])>bl+.05*D:on=T[j];break
   j+=1
  onp=on
  if on<b[ii]-4.5 and S[ii]>bl+.25*D and S[ii]-S[max(0,ii-5)]<.3*D:on=b[ii]
  elif on<b[ii]-3:on=b[ii]-3 if onp>=b[ii]-6 and S[ii]-S[max(0,ii-5)]>.06*D else max(onp,b[ii]-6)
  if onp>b[ii]-3 and S[min(ii+5,N-1)]>bl+.12*D and (onp-b[ii]<2 or (S[min(ii+5,N-1)]-S[ii])/(S[ii]-S[max(0,ii-5)]+.01)>1.05):
   if S[ii]<bl+.1*D:on=(b[ii]-6 if S[ii]>bl+.02*D and S[bc]>bl+.3*D else b[ii]-1.5)if bc-ii<=1 else(b[bc]-4.5 if onp<=b[ii] and S[bc-1]<bl+.15*D and S[bc-1]-S[ii]<.04*D else(b[ii]-9-1.5*(bc-ii)if onp>b[ii]else(onp-1.5*(bc-ii)if bc-ii<3 else onp-4.5*(bc-ii))))
   else:
    thr=bl+.05*D;i=next((i for i in range(max(1,ii-2),N)if S[i]>thr),N-1);on=b[i]-3-4.5*(S[i]-S[i-1])/D if S[i]-S[i-1]>=.1*D and bc<=ii and S[i]-S[i-1]<.3*D else(b[i]-9-9*(S[i]-S[i-1])/D if S[i]-S[i-1]>=.1*D else (b[i]-3+3*(thr-S[i-1])/(S[i]-S[i-1])+(.5 if S[i]-S[i-1]>.12*D else 0)if S[i]>S[i-1]and S[i-1]<=thr else b[i]-4.5+20*(S[i]-thr)/D+(.5 if S[i]-S[i-1]>.12*D else 0)))
  elif S[ii]>bl+.25*D and max(S[i]-S[i-1]for i in range(max(1,ii-2),min(N,ii+7)))<.2*D:
   thr=bl+.05*D;i=next((i for i in range(max(1,ii-2),N)if S[i]>thr),N-1);on=b[i]-9-9*(S[i]-S[i-1])/D if S[i]-S[i-1]>=.1*D else (b[i]-3+3*(thr-S[i-1])/(S[i]-S[i-1])+(.5 if S[i]-S[i-1]>.12*D else 0)if S[i]>S[i-1]and S[i-1]<=thr else b[i]-4.5+20*(S[i]-thr)/D)+60*(.15*D-(S[i]-S[i-1]))/D
  elif on<b[bc]-6 and S[bc]>bl+.15*D and bc>ii+2:on=(b[bc]+b[bc+1])/2 if bc+1<N and b[bc+1]-b[bc]>6 else b[bc]
  elif onp<=b[ii]-9 and S[ii]>bl+.25*D:on=onp-3
  if on<=onp and on<b[ii]-3:on+=3 if S[ii]>bl+.1*D else 1.5
  elif (S[ii]-bl)/D<.12 and on<b[ii]-3:on+=1.5
  elif (S[ii]-bl)/D<.12 and on>=b[ii]-3 and bc-ii>=2:on=b[ii]-12
  if on<b[bc]-9 and S[bc]>bl+.15*D and bc>ii+1 and (S[bc]-S[bc-1]>.15*D or S[bc-1]-S[ii]<.04*D):on=b[bc]-6
  if on>onp and on<b[bc]-1 and S[bc]-S[bc-1]>.12*D:on+=.5
 H=o+.5*q;X=[];i=n-1
 while i>=0 and(not X or T[X[-1]]-T[i]<=4):X+=[i]*(Y[i]>H);i-=1
 if 2<=len(X)<=5 and T[-1]-T[X[-1]]<14 and Y[-1]>H and Y[-1]>=max(Y[i]for i in X)*.85 and not any(S[i]>H and S[i+1]>H for i in range(N-6)):return 4,-1
 K=W.index(P);rec=sum(1 for i in range(N)if abs(i-K)>7 and S[i]>H);rn=0;rr=0
 for x in S:rr=rr+1 if x>o+.3*q else 0;rn=max(rn,rr)
 if P>o*1.3 and P>z*1.25 and z<o+.6*q and rec==0 and K<=N-4 and (S[K]>o*1.25 or P>o*1.45) and rn<=10 and (z<o+.32*q or (P>o*2.2 and S[K]<z*1.15) or (z<o+.45*q and S[-1]<S[K]-.25*q and S[-1]<S[-6]-.05*q) or (min(S[K+2:-3]or[z])<o+.25*q and S[K]>z*1.3)) and len(pts:=[T[i]for i in range(n)if abs(T[i]-b[K])<=7.5 and Y[i]>o+.45*q])>=3 and pts[-1]-pts[0]>=2.5:
  bl2=max(sorted(S[:max(1,K-2)])[(max(1,K-2))//4],.7*max(S[:max(1,K-2)]));j=next((k for k in range(n)if T[k]>=b[K]-15),n);ons=b[K]-1.5
  while j<n:
   if Y[j]>bl2+.15*(P-bl2) and M(Y[j:j+5])>bl2+.3*(P-bl2) and T[min(j+4,n-1)]-T[j]<12:ons=T[j]-.5;break
   j+=1
  return 2,ons
 if b[-1]-b[bc]<14 and z<o*1.25:return 3,-1
 if max(S[-5:])<o*1.15 and z<o*1.16:return 3,-1
 if sum(1 for i in range(max(0,bc-3))if S[i]>o+.6*(z-o))>=3 and z<o*1.35:return 3,-1
 if any(S[i]>z*.95 and S[i+1]>z*.95 for i in range(max(0,bc-6))) and z<o*1.35:return 3,-1
 if z<=o*1.16 and max(S[i+2]-S[i]for i in range(N-2))<o*.08:return 3,-1
 if z<=max(S[:d+3])*1.15 and any(S[i]<=o+.2*max(z-o,0)+.02*o and S[i+1]<=o+.2*max(z-o,0)+.02*o and S[i+2]<=o+.2*max(z-o,0)+.02*o and max(S[bc:i])>o+.5*(z-o) for i in range(bc+6,N-2)):return 3,-1
 s0=min(bc+3,N-2);m=N-s0;sx=PB[N]-PB[s0];sy=PS[N]-PS[s0];sl2=(m*(PBS[N]-PBS[s0])-sx*sy)/max(1e-9,m*(PB2[N]-PB2[s0])-sx*sx);r=sl2*(b[-1]-b[s0])
 if (r>o*.28 or sl2>o*.0046 and r>.2*(L-o))and z>M(S[s0:s0+3]or[z])*1.05 and not(M(S[-3:])<=M(S[-12:-9])+.08*(z-o) and (max(S[bc:min(N,bc+15)])-S[bc])>.7*(z-o)):return 0,on
 return 1,on
f=os.listdir("/input")[0];t,v=eval(open("/input/"+f).read()).values();l,on=C(t,v);open("/output/"+f[:-3]+".out","w").write(f'{{"label":"{"sustained_rise step_stable spike_recovery no_change insufficient_data".split()[l]}","onset_time":{on if on>=0 else "null"}}}')
