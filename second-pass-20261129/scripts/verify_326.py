"""Whole-ring area series, scanpage326; a is the ring's outer diameter."""
import sympy as s
import mpmath as m
u,k=s.symbols('u k')
A=1/s.sqrt(k);B=3*A*k/2;C=5*B*k/12;D=21*C*k/30;E=45*D*k/56
br=[A,-(B+A/2),-(C-(B-A/4)/2),-(D-(C+(B-A/2)/4)/2),-(E-(D+(C+3*(B-5*A/8)/6)/4)/2)]
F=A*s.sqrt(1-u)*(1-2*k*u)/s.sqrt(1-k*u)
ser=F.series(u,0,5).removeO()
assert all(s.simplify(ser.coeff(u,j)-br[j])==0 for j in range(5))
mu=[s.rf(s.Rational(1,2),j)/s.rf(2,j) for j in range(5)]
assert mu==[1,s.Rational(1,4),s.Rational(1,8),s.Rational(5,64),s.Rational(7,128)]
print('All five printed brackets and alpha–delta moments agree exactly.')
m.mp.dps=60
a,b,c=map(m.mpf,(10,1,2));K=a/(b+c);t=b/a
moment=a*b/m.sqrt(K)*4*m.quad(lambda th:m.cos(th)**2*m.sqrt(1-t*m.sin(th)**2)*(1-2*K*t*m.sin(th)**2)/m.sqrt(1-K*t*m.sin(th)**2),[0,m.pi/2])
# The sphere center at height b/2 lies on the offset tube of radius
# (b+c)/2 around a centerline circle of radius (a-c)/2, centered at
# height a/2. The plane-contact point has the same horizontal coordinates.
exact=4*m.quad(lambda x:m.sqrt(((b+c)/2)**2-(m.sqrt(x*x+((a-b)/2)**2)-(a-c)/2)**2),[0,m.sqrt(a*b)])
assert abs(moment-exact)<m.mpf('1e-55')
print('a10,b1,c2, moment integral and direct locus area:',m.nstr(exact,45))
print('General geometric identification remains to be read in the following derivation.')
