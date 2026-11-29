"""Skew quadrilateral projection and competing strip formulas, scanpage330."""
import sympy as s
import mpmath as m
w,L,H,J,u,v=s.symbols('w L H J u v',positive=True)
P=s.Matrix([w,u*L,u*H]);B=s.Matrix([0,L,J])
KC=P.dot(B)/s.sqrt(B.dot(B))
PK2=s.simplify(P.dot(P)-KC**2)
assert s.simplify(PK2-w*w-u*u*L*L*(H-J)**2/(L*L+J*J))==0
X=s.Matrix([w*v,L*u,u*(J+(H-J)*v)])
cross=X.diff(v).cross(X.diff(u))
assert s.simplify(cross.dot(cross)-(w*w*L*L+w*w*(J+(H-J)*v)**2+L*L*u*u*(H-J)**2))==0
z=s.symbols('z')
coeff=[s.binomial(s.Rational(1,2),j)/s.Integer(2*j+1) for j in range(5)]
assert coeff==[1,s.Rational(1,6),-s.Rational(1,40),s.Rational(1,112),-s.Rational(5,1152)]
print('KC=',KC,'PK²=',PK2,'integrated coefficients=',coeff)
m.mp.dps=35
low=m.quad(lambda t:m.sqrt(2+t*t),[0,1])
high=m.quad(lambda t:m.sqrt(5+t*t),[0,1])
true=m.quad(lambda t:m.quad(lambda z:m.sqrt(1+(1+z)**2+t*t),[0,1]),[0,1])
print('w=L=J=1,H=2: B-edge strip',low,'A-edge strip',high,'true surface',true)
assert low<true<high
