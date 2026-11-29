"""Reciprocal/square-root surface integrals and original errors on334."""
import sympy as s
import mpmath as m
a,b,u,v=s.symbols('alpha beta u v',positive=True)
F=1+a*u*u+b*v*v
assert s.simplify(s.diff(u*s.sqrt(F),u)+s.diff(v*s.sqrt(F),v)-3*s.sqrt(F)+1/s.sqrt(F))==0
G=s.atan(v*s.sqrt(a*b)/s.sqrt(1+a+b*v*v))/s.sqrt(a*b)
assert s.simplify(s.diff(G,v)-1/((1+b*v*v)*s.sqrt(1+a+b*v*v)))==0
# Integration by parts in v after integrating in u gives
# I=asinh(sqrt(a/(1+b)))/sqrt(a)
#  +asinh(sqrt(b/(1+a)))/sqrt(b)
#  -atan(sqrt(a*b/(1+a+b)))/sqrt(a*b).
# atan here equals asin(sqrt(a*b/((1+a)(1+b)))); all a,b>0.
# Divergence identity gives3J=I+boundary_u+boundary_v.
m.mp.dps=45
a,b=m.mpf(1)/5,m.mpf(3)/10
E=m.asinh(m.sqrt(a/(1+b)))/m.sqrt(a/(1+b))
W=m.asinh(m.sqrt(b/(1+a)))/m.sqrt(b/(1+a))
q=a*b/((1+a)*(1+b));S=m.asin(m.sqrt(q))/m.sqrt(q)
I=E/m.sqrt(1+b)+W/m.sqrt(1+a)-S/m.sqrt((1+a)*(1+b))
Idirect=m.quad(lambda x:m.quad(lambda y:1/m.sqrt(1+a*x*x+b*y*y),[0,1]),[0,1])
J=(I+(E*m.sqrt(1+b)+W*m.sqrt(1+a))/2+m.sqrt(1+a+b))/3
Jdirect=m.quad(lambda x:m.quad(lambda y:m.sqrt(1+a*x*x+b*y*y),[0,1]),[0,1])
assert abs(I-Idirect)<m.mpf('1e-40')
assert abs(J-Jdirect)<m.mpf('1e-40')
print('alpha.2,beta.3: I=',I,'J=',J)
print('Original334 errors:348→384; sqrt(alpha+1)^6→power7; missingt22; finalS sign+→−.')
# Coefficient of alpha^j beta^k in I:
for k in range(4):
 print('row',k,[s.binomial(-s.Rational(1,2),j+k)*s.binomial(j+k,j)/((2*j+1)*(2*k+1)) for j in range(5)])
