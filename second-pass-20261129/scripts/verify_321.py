"""Torus-series recurrence and oriented locus area on scanpage 321."""
import sympy as s
import mpmath as m
u,p,q=s.symbols('u p q')
Q=1-4*p*u+4*p*q*u*u
G=(1-2*q*u)/s.sqrt(Q)
assert s.simplify(s.diff(G,u)-2*(p-q)*Q**s.Rational(-3,2))==0
assert s.simplify(Q*s.diff(G,u,2)+s.Rational(3,2)*s.diff(Q,u)*s.diff(G,u))==0
D=[s.expand(G.series(u,0,6).removeO()).coeff(u,j)*s.rf(s.Rational(3,2),j)/s.rf(3,j) for j in range(6)]
for j in range(2,6):
 rhs=s.Rational((2*j-1)*(2*j+1),j*(j+2))*p*(D[j-1]-s.Rational(j*(j-2),(j-1)*(j+1))*q*D[j-2])
 assert s.simplify(D[j]-rhs)==0
print('normalized D0..D5:',[s.factor(x) for x in D])
m.mp.dps=60
k,l,d=map(m.mpf,(10,2,1));R=(k-l)/2;rho=(l+d)/2
pv=(k+d)*(l+d)/(k*k+2*k*d);qv=(l+d)/(k+d)
D0=m.pi/4*pv*(l+d)*m.sqrt(k*k+2*k*d)
v=[D0,(pv-qv)*D0]
for j in range(2,500):
 v.append(m.mpf((2*j-1)*(2*j+1))/(j*(j+2))*pv*(v[-1]-m.mpf(j*(j-2))/((j-1)*(j+1))*qv*v[-2]))
area=2*rho*rho*m.quad(lambda t:m.sin(t)**2*(R+rho*m.cos(t))/m.sqrt((R+rho*m.cos(t))**2-(d/2)**2),[0,m.pi])
assert abs(area-sum(v))<m.mpf('1e-55')
print('torus k10,l2,d1 corrected recurrence and exact area:',m.nstr(area,45))
# Sphere center on one leg: X=sqrt((R+rho*cos(theta))²-(d/2)²),
# Y=rho*sin(theta), with k outer diameter and l tube diameter.
# u=(1-cos(theta))/2 produces the Beta(3/2,3/2) moments above.
# First real singularity u=k/(2(l+d)); 2(l+d)<k suffices for the
# entire integration interval to lie inside the power-series disk.
t,A,B,P=s.symbols('t A B P',real=True)
X=-P*t/(2*s.pi)+(A+B)*s.sin(t)/2-B*s.sin(2*t)/2
Y=A/2-(A+B)*s.cos(t)/2+B*s.cos(2*t)/2
oriented=s.integrate(-Y*s.diff(X,t),(t,0,2*s.pi))
assert s.simplify(oriented-(A*P/2+s.pi*((A+B)**2+2*B**2)/4))==0
print('Problem 34 oriented area:',s.factor(oriented))
