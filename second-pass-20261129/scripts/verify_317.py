"""Conditional geometric reconstructions of scanpage317; original print retained."""
import sympy as s
import mpmath as mp
q=s.symbols('q',positive=True)
F=8*(s.acos(s.sqrt(q))-s.sqrt(q*(1-q)))
assert s.simplify(s.diff(F,q)+8*s.sqrt((1-q)/q))==0
q0=(3-s.sqrt(5))/4
assert s.simplify(4*q0*q0-6*q0+1)==0
assert s.simplify((16*s.sqrt(q0*(1-q0)))**2-(4*s.sqrt(s.sqrt(20)-2))**2)==0
# Spherical area uses both hemispheres. F(q) is area above the internally
# tangent disk of radius1-q, centered at x=q on the unit sphere projection.
# Shaded area=2[F(q)-F(1-q)-F(2q)], 0<q<1/2.
mp.mp.dps=40
f=lambda v:8*(mp.acos(mp.sqrt(v))-mp.sqrt(v*(1-v)))
v=(3-mp.sqrt(5))/4
print('sphere optimum small radius / sphere radius:',v)
print('shaded area at maximum:',2*(f(v)-f(1-v)-f(2*v)))
print('central lens area:',f(2*v))
print('outside one disjoint large/small pair:',4*mp.pi-f(v)-f(1-v))
print('printed area, diameter2:',4*mp.sqrt(mp.sqrt(20)-2))
# A single-turn parametrization, up to rotation: z=k(Ae^it+e^2it)/2.
A,C,k,t=s.symbols('A C k t',real=True)
X=k*(A*s.cos(t)+s.cos(2*t))/2
Y=k*(A*s.sin(t)+s.sin(2*t))/2
B=A*A+2
area=s.integrate(s.expand_trig((X*s.diff(Y,t)-Y*s.diff(X,t))/2),(t,-s.pi,s.pi)).simplify()
Mx=s.integrate(s.expand_trig(X*X*s.diff(Y,t)/2),(t,-s.pi,s.pi)).simplify()
assert s.simplify(area-s.pi*k*k*B/4)==0
assert s.simplify(Mx/area-k*A*A/(2*B))==0
print('single-turn total area:',area,'centroid X:',s.simplify(Mx/area))
# At the centroid line: C^2+(A/2)C = 1-1/B.
assert s.simplify((k*(A*C+2*C*C-1)/2-k*A*A/(2*B))/k-(C*C+A*C/2-(1-1/B)))==0
# Right segment area from the boundary integral, with u=acos C and v=sin u.
u,w=s.symbols('u w',real=True)
boundary=(B*u+3*A*w-w*(A*C+2*C*C-1)*(A+2*C))/4
reconstructed=B*(u-C*w)/4+(A+C)*w*(1-C*C)
assert s.expand(boundary-reconstructed)==0
print('right area / k² = B*(acos(C)-C*sqrt(1-C²))/4+(A+C)*(1-C²)^(3/2)')
print('left area / k² = B*(pi-acos(C)+C*sqrt(1-C²))/4-(A+C)*(1-C²)^(3/2)')
