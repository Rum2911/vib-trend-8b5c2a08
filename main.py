import json,math,os
from itertools import accumulate as ac
lg=math.log
def md(a):s=sorted(a);n=len(s);return s[n//2]if n&1 else.5*(s[n//2-1]+s[n//2])
def qn(a,q):s=sorted(a);return s[min(len(s)-1,max(0,int(q*(len(s)-1))))]
def ma(a,m):return 0.if len(a)<2 else 1.4826*md([abs(x-m)for x in a])
def solve(T,V):
 n=len(T);L=[lg(v)for v in V];S=sorted((L[i],i)for i in range(n));bc=0;lm=n-3
 if lm>=1:
  ts=[T[i]for _,i in S];l0=[0]+list(ac(ts,min));l1=[0]+list(ac(ts,max))
  h0=list(ac(ts[::-1],min))[::-1];h1=list(ac(ts[::-1],max))[::-1]
  for c in range(1,lm+1):
   g=S[c][0]-S[c-1][0];u=S[c//2][0];v=S[c+(n-c)//2][0];d=v-u;vc=V[S[c-1][1]]
   if g<.38 or S[c-1][0]-S[c//5][0]>2.5 or S[c-1][0]-S[(c-1)//2][0]>2.3 or v-S[c-1][0]<.92 or(n-c<=3 and c>=15 and d<2.5):continue
   if(d>=1.75 or(c>=3 and d>=1.15 and vc<.4))if h0[c]<l1[c]and h1[c]>l0[c]else((d>=2.1 and g>=.75)or(c>=3 and d>=1.5 and vc<.3)):bc=c
 Ia=[i for i in range(n)if L[i]>=S[bc][0]]if bc else list(range(n))
 ta=[T[i]for i in Ia];ya=[L[i]for i in Ia];M=len(ta)
 if M<15 or ta[-1]-ta[0]<14:return"insufficient_data",None
 w=2 if M>500 else 4
 rs=[abs(ya[j]-md([ya[u]for u in range(max(0,j-w),min(M,j+w+1))if u!=j]))for j in range(M)]
 s0=max(.025,1.4826*md(rs));io=[r>max(.38,5*s0)for r in rs];kp=[1]*M;j=0
 while j<M:
  if not io[j]:j+=1;continue
  k=j
  while k<M and io[k]:k+=1
  if k-j==1:
   if not(0<j<M-1 and(Ia[j]-Ia[j-1]>1 or ta[j]-ta[j-1]>=3)and ya[j]>ya[j+1]>md(ya[max(0,j-5):j])+max(.1,2*s0)):kp[j]=0
  elif k-j==2 and 0<j and k<M and ta[k-1]-ta[j]<.3:kp[j]=kp[j+1]=0
  j=k
 if kp[-1]and M>=7:
  pe=[ya[u]for u in range(M-7,M-2)if kp[u]]
  if len(pe)>=3:
   me=md(pe);se=max(s0,ma(pe,me))
   if abs(ya[-1]-me)>max(.4,5.2*se)and(not kp[-2]or abs(ya[-2]-me)<=max(.18,2.8*se)):kp[-1]=0
 Ig=[j for j in range(M)if kp[j]]
 if len(Ig)<12:Ig=list(range(M))
 tg=[ta[j]for j in Ig];yg=[ya[j]for j in Ig];Mg=len(tg);yc=list(yg)
 for k in range(1,Mg):
  nf=(Ia[Ig[k]]-Ia[Ig[k-1]])-(Ig[k]-Ig[k-1]);dg=tg[k]-tg[k-1]
  if not(dg>=3.5 or(nf>=3 and dg>=2)):continue
  if tg[-1]-tg[k]<5:
   if k>=6 and Mg-k>=2:
    st=md(yg[max(0,k-15):k])
    if yg[k]-st>max(.14,2.8*s0)and max(yg[k:])<=yg[k]+max(.08,2*s0)and yg[-1]-st<.68*(yg[k]-st)and yg[k]-yg[-1]>max(.1,2*s0):
     for u in range(k,Mg):yc[u]=min(yc[u],st)
   continue
  ps=[yg[u]for u in range(k,Mg)if 4<=tg[u]-tg[k]<=22]
  if len(ps)<3:ps=[yg[u]for u in range(k,Mg)if tg[u]-tg[k]>=3.5]
  if len(ps)<3:continue
  st=md(ps);ti=[u for u in range(k,Mg)if tg[u]-tg[k]<=4.5]
  if yg[k]-st>max(.12,2.5*s0)and len(ti)>=2 and max(yg[u]for u in ti)<=yg[k]+max(.08,2*s0)and(yg[ti[-1]]<yg[k]-.08 or yg[ti[-1]]-st<.6*(yg[k]-st)):
   for u in ti:
    if tg[u]-tg[k]<=4:yc[u]=min(yc[u],st)
 bw=max(1.,(tg[-1]-tg[0])/180);B={}
 for k in range(Mg):B.setdefault(int((tg[k]-tg[0])/bw),[]).append(k)
 G=list(B.values());tb=[sum(tg[k]for k in g)/len(g)for g in G];yb=[md([yc[k]for k in g])for g in G];fk=[g[0]for g in G];lk=[g[-1]for g in G];Nb=len(tb)
 df=[abs(yb[i]-yb[i-1])/1.4142 for i in range(1,Nb)if tb[i]-tb[i-1]<=5*bw]
 if len(df)<4:df=[abs(yb[i]-yb[i-1])/1.4142 for i in range(1,Nb)]
 sg=max(.028,1.4826*md(df))if df else max(.028,s0)
 ka=[k for k in range(1,Mg)if Ig[k]>=6 and ta[Ig[k]-1]-ta[0]>=10]
 kn=ka[0]if ka else None;k2=[k for k in ka if M-Ig[k]>=7 and ta[-1]-ta[Ig[k]]>=14];kx=k2[-1]if k2 else None
 P=lambda x:[0.]+list(ac(x))
 Pt,Ptt,Py,Pty,Pyy=P(tb),P(t*t for t in tb),P(yb),P(t*y for t,y in zip(tb,yb)),P(y*y for y in yb)
 sy=Py[Nb];syy=Pyy[Nb];sn=max(1e-12,syy-sy*sy/Nb)
 def ss(l,r):return 0.if r<=l else max(0.,Pyy[r]-Pyy[l]-(Py[r]-Py[l])**2/(r-l))
 def fh(b,r):
  if r<=b or tb[r]-tb[b]<=1e-9:su=suu=float(Nb-b);suy=Py[Nb]-Py[b]
  else:
   t0=tb[b];iv=1/(tb[r]-t0);cm=r-b;stm=Pt[r]-Pt[b];sttm=Ptt[r]-Ptt[b];sym=Py[r]-Py[b];stym=Pty[r]-Pty[b];cp=Nb-r
   su=(stm-cm*t0)*iv+cp;suu=(sttm-2*t0*stm+cm*t0*t0)*iv*iv+cp;suy=(stym-t0*sym)*iv+Py[Nb]-Py[r]
  dn=suu-su*su/Nb
  if dn<=1e-12:return 1e30,0.
  dl=(suy-su*sy/Nb)/dn
  return max(1e-12,syy-(sy-dl*su)/Nb*sy-dl*suy),dl
 def fq(b):
  t0=tb[b];dt=tb[-1]-t0
  if dt<12:return 1e30,0.
  s1=s2=s12=s22=s1y=s2y=0.
  for i in range(b,Nb):
   u=(tb[i]-t0)/dt;u2=u*u;y=yb[i];s1+=u;s2+=u2;s12+=u*u2;s22+=u2*u2;s1y+=u*y;s2y+=u2*y
  c1=s2-s1*s1/Nb;c2=s12-s1*s2/Nb;c3=s22-s2*s2/Nb;y1=s1y-s1*sy/Nb;y2=s2y-s2*sy/Nb;D=c1*c3-c2*c2
  if D<=1e-12:return 1e30,0.
  a=(y1*c3-y2*c2)/D;c=(c1*y2-c2*y1)/D
  if a<.15*max(0.,a+c):
   sw=.2*s1+.8*s2;sww=.04*s2+.32*s12+.64*s22;swy=.2*s1y+.8*s2y;dn=sww-sw*sw/Nb
   if dn<=1e-12:return 1e30,0.
   g=(swy-sw*sy/Nb)/dn
   if g<=.14:return 1e30,0.
   return max(1e-12,syy-(sy-g*sw)/Nb*sy-g*swy),g
  if a+c<=.14 or a+2*c<0:return 1e30,0.
  return max(1e-12,syy-((sy-a*s1-c*s2)/Nb*sy+a*s1y+c*s2y)),a+c
 sl=1e30
 for b in range(1,Nb):
  ia=Ig[fk[b]]
  if M-ia<7 or ta[-1]-ta[ia]<14:
   s,dl=fh(b,b)
   if dl>.15 and s<sl:sl=s
 if kn is not None and kx is not None and kn<=kx and Nb>=6:
  vb=[b for b in range(2,Nb-1)if fk[b]<=kx and lk[b-1]>=kn-1]or[b for b in range(1,Nb-1)if tg[kn]-bw<=tb[b]<=tg[kx]+bw]
  def ri(pv,qv):
   m0=md(pv)
   if len(pv)<6 or not qv:return 1,m0,max(sg,ma(pv,m0)),0
   q2,q8=qn(pv,.2),qn(pv,.8)
   if q8-q2>max(.24,4*sg):
    mr=.5*(q2+q8);lc=[x for x in pv if x<mr];hc=[x for x in pv if x>=mr]
    if len(lc)>=3 and len(hc)>=3:
     ml,mh=md(lc),md(hc);sw=max(.025,.5*(ma(lc,ml)+ma(hc,mh)))
     if mh-ml>max(.24,3.8*sw):return(0,m0,sw,1)if qn(qv,.9)-mh<max(.22,4*sw)else(1,mh,sw,1)
   return 1,m0,max(sg,ma(pv,m0)),0
  ln=lg(Nb);ic=lambda s,p:Nb*lg(max(1e-12,s)/Nb)+p*ln;bm=bl=bq=bs=None
  for b in vb:
   for s,dl,r,p,th,k in((*fh(b,b),b,3,.12,0),(*fh(b,Nb-1),Nb-1,3.2,.14,1),(*fq(b),Nb-1,4.4,.16,2)):
    if dl>th:
     if k==1 and(bl is None or s<bl[0]):bl=(s,b)
     if k==2 and(bq is None or s<bq[0]):bq=(s,b)
     v=ic(s,p)
     if bm is None or v<bm[0]:bm=(v,s,b,r,dl,k)
   sp=tb[-1]-tb[b];mg=0.
   for r in range(b+1,Nb-1):
    mg=max(mg,tb[r]-tb[r-1])
    if mg>6:break
    if r>=b+2 and tb[r]-tb[b]<=min(25,.5*sp)and tb[-1]-tb[r]>=7:
     s,dl=fh(b,r)
     if dl>.16:
      v=ic(s,4.6)
      if bm is None or v<bm[0]:bm=(v,s,b,r,dl,3)
   kb=fk[b];tb0=tg[kb];m0=Py[b]/b
   for e in range(b,Nb-1):
    ke=lk[e]
    if ke-kb+1<3 or tg[ke]-tb0<1.5:continue
    if Mg-1-ke<3:break
    me=(Py[e+1]-Py[b])/(e-b+1);mr=(Py[Nb]-Py[e+1])/(Nb-1-e)
    if me-m0<max(.18,4*sg)or(me-mr)/max(1e-9,me-m0)<.5 or me-mr<max(.12,2.8*sg):continue
    v=ic(ss(0,b)+ss(b,e+1)+ss(e+1,Nb),4.5)
    if bs is None or v<bs[0]:bs=(v,b,e)
  bn=ic(sn,1);cd=[]
  if bm is not None:
   im,sm,b0,r0,dm,mk=bm
   if sl>=sm*.62:
    ok,mr,sf,ib=ri(yb[:b0],yb[b0:]);ep=[yb[i]for i in range(b0,Nb)if tb[i]<=ta[-1]-7]
    mp=md(yb[:b0]);lf=max(dm,md(yb[max(b0,Nb-max(3,(Nb-b0)//4)):])-mp)
    if ok and ep and(max(ep)>mp+max(.1,2*sg)or md(ep)>mp+max(.06,1.4*sg))and lf>=max(.16,3.5*sg)and 1-sm/sn>=.22 and bn-im>5:
     to=tb[b0];sp=tb[-1]-to;h=max(1,(Nb-b0)//2)
     mv=[yb[i]for i in range(b0,Nb)if to+.28*sp<=tb[i]<=to+.65*sp]or yb[b0:b0+h]
     lv=[yb[i]for i in range(b0,Nb)if tb[i]>=to+.65*sp]or yb[b0+h:]
     ym,yl=md(mv),md(lv);tg0=max(1e-6,(qn(lv,.8)-mr)if ib else(yl-mp));lg0=(qn(lv,.8)-qn(mv,.8))if ib else(yl-ym)
     hp=[(tb[i],yb[i])for i in range(b0,Nb)if tb[i]>=to+.42*sp];rh=0.
     if len(hp)>=3:
      mt=sum(p[0]for p in hp)/len(hp);my=sum(p[1]for p in hp)/len(hp);dn=sum((p[0]-mt)**2 for p in hp)
      if dn>1e-9:rh=sum((p[0]-mt)*(p[1]-my)for p in hp)/dn*(hp[-1][0]-hp[0][0])
     s_st=fh(b0,b0)[0];s_ln=fh(b0,Nb-1)[0]
     if ib:ir=qn(lv,.88)-qn(mv,.88)>max(.16,.24*tg0,2.5*sf)and qn(lv,.2)-qn(mv,.2)>max(.12,2*sf)and rh>.1
     else:ir=(lg0>max(.06,.16*tg0,1.4*sg)and rh>max(.05,.12*tg0,1.2*sg))or((r0==Nb-1 or mk==2)and min(s_ln,sm)<s_st*.72 and rh>max(.04,.1*tg0))
     cd.append((bn-im,"sustained_rise"if ir else"step_stable",b0,Nb-1,mr,lf,ib,sf))
  if bs is not None:
   is_,b0,e0=bs;ok,mr,sf,ib=ri(yb[:b0],yb[b0:e0+1]);mp=md(yb[:b0]);ey=yb[b0:e0+1];ry=yb[e0+1:]
   me,p7,mre=md(ey),qn(ey,.75),md(ry);rf1=(p7-mre)/max(1e-9,p7-mp)
   if ok and not(len(ry)>=4 and qn(ry,.85)>=me-max(.1,2*sg))and p7-qn(yb[:b0],.9)>=max(.08,1.5*sg)and me-mp>=max(.18,3.8*sg,2.4*sf)and rf1>=.5 and(me-mre)/max(1e-9,me-mp)>=.44 and bn-is_>6.5:
    cd.append((bn-is_+(6 if rf1>=.58 and not ib else 0),"spike_recovery",b0,e0,mr,me-mp,ib,sf))
  if cd:
   _,lb,bw0,ew0,mr,lf,ib,sf=max(cd)
   def cu(ix,yv,t,ok=None):
    c=0.;b=1e30;r=ix[0]
    for k in ix:
     if(ok is None or ok(k))and c<b:b=c;r=k
     c+=yv[k]-t
    return r,c<b
   if lb=="step_stable":
    for bi in range(max(1,bw0-2),min(Nb,bw0+2)):
     if tb[bi]-tb[bi-1]>=4 and yb[bi-1]<mr+.2 and yb[bi]>mr+.22:
      ia=Ig[max(kn,min(kx,fk[bi]))]
      return lb,round(max(T[0],min(T[-1],.5*(ta[ia-1]+ta[ia]))),4)
   if lb=="sustained_rise":
    q0=bq[1]if(bq is not None and(bl is None or bq[0]<bl[0]*.985))else(bl[1]if bl is not None else bw0)
    mp=md(yb[:q0]);sp0=max(sg,ma(yb[:q0],mp));tq=tb[q0];dq=max(1.,tb[-1]-tq)
    uq=[(tb[i]-tq)/dq for i in range(q0,Nb)];u2=sum(u*u for u in uq);u3=sum(u**3 for u in uq);u4=sum(u**4 for u in uq)
    y1=sum(u*(yb[q0+j]-mp)for j,u in enumerate(uq));y2=sum(u*u*(yb[q0+j]-mp)for j,u in enumerate(uq))
    cc=(u2*y2-u3*y1)/max(1e-12,u2*u4-u3*u3);ny=[yb[i]for i in range(q0,Nb)if tb[i]<=tq+4.5]
    if ib:w0,w1,tr=tq-2.5,tq+4.,mr+max(.08,2*sf)
    elif cc<.05 and ny and max(ny)<mp+max(.09,2*sp0):w0,w1,tr=tq-1.5,tq+15.,mp+max(.06,min(.16*lf,1.25*sp0))
    else:w0,w1,tr=tq-3.5,tq+1.5,mp+(max(.08,min(.16*lf,1.15*sp0))if sp0>1.7*sg else max(.05,min(.14*lf,1.15*sg)))
    ks=[k for k in range(kn,kx+1)if w0<=tg[k]<=w1]
    if not ks:kb=min(range(kn,kx+1),key=lambda k:abs(tg[k]-tq))
    else:
     kb,f=cu(ks,yc,tr)
     if f and ks[-1]+1<=kx and tg[ks[-1]+1]<=w1+.5:kb=ks[-1]+1
   else:
    tr=mr+max(.1,min(.32*lf,2.4*sf));hb=min(ew0,bw0+6)
    bu,f=cu(range(max(1,bw0-5),hb+1),yb,tr)
    if f:bu=hb
    kl=max(kn,fk[max(1,bu-1)]);kh=min(kx,lk[min(Nb-1,bu+1)]+1)
    kb=max(kn,min(kx,fk[bu]))if kl>kh else cu(range(kl,min(Mg,kh+2)),yc,tr,lambda k:k<=kx and tg[k]<=tb[bu]+3)[0]
   ia=Ig[kb]
   return lb,round(max(T[0],min(T[-1],.5*(ta[ia-1]+ta[ia]))),4)
 if Mg>=8:
  bp=yg[:-5];mp0=md(bp);sp0=max(.03,ma(bp,mp0));et=mp0+max(.12,2.8*sp0);mt0=0
  while mt0<Mg-6 and yg[Mg-1-mt0]>et:mt0+=1
  if 2<=mt0<=5:
   pr,tl=yg[:-mt0],yg[-mt0:];mp=md(pr);sp=max(.03,ma(pr,mp));mt=md(tl)
   if mt>mp+max(.16,3.6*sp)and min(tl)>mp+max(.1,2.5*sp):
    i0=Ig[Mg-mt0]
    if ta[-1]-.5*(ta[i0-1]+ta[i0])<7:
     pb=[yb[i]for i in range(Nb)if tb[i]<tg[Mg-mt0]-.5];nr=1
     if len(pb)>=6:
      q2,q8=qn(pb,.2),qn(pb,.85)
      if(q8-q2>max(.24,4*sg)and mt<=q8+max(.12,2.5*sg))or sum(x>=mt-max(.08,1.6*sg)for x in pb)>=3:nr=0
     hg=Ia[i0]-Ia[i0-1]>1 or ta[i0]-ta[i0-1]>=3
     if nr and not(hg and tl[-1]-mp<.72*(tl[0]-mp)and tl[0]-tl[-1]>max(.08,1.8*sp)):return"insufficient_data",None
 return"no_change",None
def main():
 os.umask(18);id=os.environ.get("MAKEFUN_INPUT_DIR","/input");od=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(od,exist_ok=True)
 for fn in sorted(os.listdir(id)):
  if fn.endswith(".in"):
   d=json.load(open(os.path.join(id,fn)))
   l,o=solve(d["timestamps"],d["values"])
   open(os.path.join(od,fn[:-3]+".out"),"w").write(f'{{"label":"{l}","onset_time":{"null"if o is None else o}}}\n')
if __name__=="__main__":main()
