from fractions import Fraction as F
from itertools import product
from math import isqrt, factorial
import csv,json, pathlib, sys
import sympy as s
D=pathlib.Path(__file__).parent

def upper_sqrt(x, den=1000):
    assert x>=0
    n=(x.numerator*den*den+x.denominator-1)//x.denominator
    k=isqrt(n)
    if k*k<n:k+=1
    out=F(k,den); assert out*out>=x
    return out

def inverse_fraction(M):
    n=len(M); A=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(M)]
    for k in range(n):
        p=next(i for i in range(k,n) if A[i][k]); A[k],A[p]=A[p],A[k]
        z=A[k][k]; A[k]=[x/z for x in A[k]]
        for i in range(n):
            if i!=k:
                z=A[i][k]; A[i]=[x-z*y for x,y in zip(A[i],A[k])]
    return [row[n:] for row in A]

def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

hil=[]
for a,b,d,c,k in product([2,3,5,8],[1,2],range(5),[F(1,2),F(1)],[F(0),F(3,2)]):
    c2=F(d*d,3); delta=(a*b-c2)/(a+b)
    passgate=delta>0
    crude=(F(min(a,b)**2)>c2)
    M=[[F(a)-c*c,-k,F(d,3),c],[k,F(a+1),F(0),F(0)],[F(d),F(0),F(b),F(0)],[c,F(0),F(0),F(0)]]
    I=[[F(i==j) for j in range(4)] for i in range(4)]
    inv=inverse_fraction(M); assert matmul(M,inv)==I and matmul(inv,M)==I
    gram=[F(1),F(1),F(1,3),F(1)]
    hs=sum(gram[i]/gram[j]*inv[i][j]**2 for i in range(4) for j in range(4))
    hil.append(dict(a=a,b=b,d=d,s0=str(c),k=str(k),delta=str(delta),pass_gate=passgate,crude=crude,hs2=str(hs)))
assert len(hil)==160
assert sum(x['pass_gate'] for x in hil)==136
assert sum(x['pass_gate'] and not x['crude'] for x in hil)==40

# Exact Gaussian moments, divided by pi^(3/2).
def gm(a):
    if a%2:return F(0)
    n=a//2;return F(factorial(2*n),4**n*factorial(n))
def integrate_poly(p,vars):
    p=s.Poly(s.expand(p),*vars);out=F(0)
    for ex,c in p.terms():
        out+=F(int(c.p),int(c.q))*gm(ex[0])*gm(ex[1])*gm(ex[2])
    return out
x,y,z=s.symbols('x y z',real=True); vs=(x,y,z); rs=x*x+y*y+z*z; w=s.Matrix([-y,x,0])
# w exp(-r^2/2), derivative numerator
J=w.jacobian(vs)-w*s.Matrix([vs]); L=(s.Rational(7,2)-rs/2)*w
assert integrate_poly(w.dot(w),vs)==1
assert integrate_poly(sum(v*v for v in J),vs)==F(5,2)
assert integrate_poly(rs*L.dot(L),vs)==F(315,32)
assert integrate_poly(rs*w.dot(w),vs)==F(5,2)
# Direct linear residual and energy check
lap=s.Matrix([sum(s.diff(w[i],v,2)-2*v*s.diff(w[i],v)+(v*v-1)*w[i] for v in vs) for i in range(3)])
assert all(s.expand(v)==0 for v in lap-(rs-5)*w)
assert integrate_poly((w+J*s.Matrix(vs)).dot(w)/2-lap.dot(w),vs)==F(9,4)
assert s.expand(w.dot(J*w))==0

# Joint exclusion radii: exact rational margins with outward rational square roots.
def cert(A,B,m,eta):
    p=A*A+B*B/2; q=m*m*B*B/2; M=6*(abs(A)+abs(B))
    W=upper_sqrt(15*p); L=2*upper_sqrt(6*(F(315,32)*p+F(5,2)*q)); T=2*upper_sqrt(15*q)
    D=F(45,4)*p; K=L+8*M*W; Q=4*M
    def gap(r):return D-K*r-Q*r*r-eta*T*(W+r)
    if gap(0)<=0: rad=F(0);ok=False
    else:
        lo,hi=0,10000
        while gap(F(hi,10000))>0:hi*=2
        while hi-lo>1:
            mid=(hi+lo)//2
            if gap(F(mid,10000))>0:lo=mid
            else:hi=mid
        rad=F(lo,10000);ok=rad>0
        assert gap(rad)>0 and gap(rad+F(1,10000))<=0
    return dict(A=str(A),B=str(B),m=m,eta=str(eta),r=str(rad),margin=str(gap(rad)),pass_gate=ok,D=str(D),K=str(K),Q=str(Q),T=str(T),W=str(W))
gauss=[]
for A,B in product(map(F,[0,F(1,4),F(1,2),1,2]),map(F,[0,F(1,4),F(1,2),1])):
    if not(A or B):continue
    for m in ([1] if B==0 else [1,2,3]):
        for eta in [F(0),F(1,8),F(1,4),F(1,2)]:gauss.append(cert(A,B,m,eta))
assert len(gauss)==196
static=next(g for g in gauss if g['A']=='1' and g['B']=='0' and g['eta']=='0')
assert F(static['r'])>=F(1,20)
# Guard: squared comparison must never accept negative quantities; zero strict margin is rejected.
assert not(-F(1)>0) and not(F(0)>0)
# Rational moment identity: recurrence in each exponent, for a family with integrability checked.
def ratmoment(a,k,R):
    n=sum(a);b=k-n-2
    assert b>=0 and R>0
    h=lambda j:F(factorial(2*j),4**j*factorial(j))
    return R**(2*n+3-2*k)*h(a[0])*h(a[1])*h(a[2])*h(b)/factorial(k-1)
mom=[]
for a in product(range(3),repeat=3):
    for b in [1,2,3,4]:
        k=sum(a)+b+2;R=F(2);I=ratmoment(a,k,R);aa=(a[0]+1,a[1],a[2]);I2=ratmoment(aa,k,R)
        ratio=F(2*a[0]+1,2*b-1)*R**2
        assert I2==I*ratio
        mom.append(dict(a=str(a),k=k,I=str(I),ratio=str(ratio),I2=str(I2)))
# finite rank determinant stability toy (exact 2 x 2), separate from actual spectrum
cone=[]
for a,b,c,d in product([F(2),F(3),F(4)],[F(1,10),F(1,2)],[F(1,10),F(1,2)],[F(1,4),F(1,2)]):
    theta=F(1,2);g=a-b*theta; slack=theta*g-c-d*theta
    if slack>=0 and g>1:
        xx,yy=F(1),F(0)
        for _ in range(12):
            xx,yy=a*xx-b*yy,c*xx+d*yy
            assert xx>0 and abs(yy)<=theta*xx
        assert xx>=g**12
    cone.append(dict(a=str(a),b=str(b),c=str(c),d=str(d),g=str(g),slack=str(slack),pass_gate=slack>=0 and g>1))
# Exact polynomial identity for B2: divergence-free fields generated by curls of monomial vector potentials.
loc=0
for ex in product(range(4),repeat=3):
    if sum(ex)==0 or sum(ex)>4:continue
    mon=x**ex[0]*y**ex[1]*z**ex[2]
    for j in range(3):
        pot=[0,0,0];pot[j]=mon;P=s.Matrix(pot)
        curl=lambda V:s.Matrix([s.diff(V[2],y)-s.diff(V[1],z),s.diff(V[0],z)-s.diff(V[2],x),s.diff(V[1],x)-s.diff(V[0],y)])
        W=curl(P)
        if W==s.zeros(3,1):continue
        assert s.expand(sum(s.diff(W[i],vs[i]) for i in range(3)))==0
        # homogeneous degree d: integral gives W cross y/(d+2)
        A=W.cross(s.Matrix(vs))/(sum(ex)+1)
        assert all(s.expand(v)==0 for v in curl(A)-W)
        loc+=1
# verify highest mode witness by direct symbolic differentiation at sphere point
# Use derivatives of q^p at q=1, after substitute exact point (no complex powers evaluated off sphere).
p=s.symbols('p'); f=y*z*rs**p/(4*s.I)
U=s.Matrix([0,s.diff(f,z),-s.diff(f,y)])
Jadv=(U.jacobian(vs)*U)
C=s.Matrix([s.diff(Jadv[2],y)-s.diff(Jadv[1],z),s.diff(Jadv[0],z)-s.diff(Jadv[2],x),s.diff(Jadv[1],x)-s.diff(Jadv[0],y)])
pts=[(s.Rational(3,5),s.Rational(4,5),0),(s.Rational(2,3),s.Rational(2,3),s.Rational(1,3)),(1,0,0),(0,1,0),(0,0,1)]
wit=[]
for pt in pts:
    v=[s.simplify(e.subs(dict(zip(vs,pt))).subs(p,-1-2*s.I)) for e in C]
    wit.append([str(e) for e in v])
assert wit[0]==['0','0','63/125 - 66*I/125'],wit[0]
for name,rows in [('hilbert',hil),('gaussian',gauss),('moment',mom),('cone',cone)]:
    with open(D/(name+'.csv'),'w') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
summary={'hilbert_cases':len(hil),'hilbert_sufficient':136,'additional_over_crude':40,'gaussian_cases':len(gauss),'gaussian_sufficient':sum(g['pass_gate'] for g in gauss),'gaussian_static':static,'moment_cases':len(mom),'cone_cases':len(cone),'cone_sufficient':sum(g['pass_gate'] for g in cone),'localization_polynomial_cases':loc,'fourth_harmonic':wit,'python':sys.version.split()[0],'sympy':s.__version__}
(D/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
