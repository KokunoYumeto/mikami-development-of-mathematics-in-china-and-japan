"""Exact recurrence identity and geometric counterchecks for scanpage320."""
import mpmath as m
import sympy as s
z,e,f=s.symbols('z e f')
g=s.sqrt((1-e*z)/(1-f*z))
assert s.simplify((1-(e+f)*z+e*f*z*z)*s.diff(g,z)-(f-e)*g/2)==0
# Combined with moment mu_j=binom(2j,j)/4^j, this gives exactly
# D_j=(2j-1)/(4j²)*[(k+(j-1)l)D_(j-1)
#                  -(j-2)(2j-3)/(j-1)*t*D_(j-2)],
# k=f-e,l=2(f+e),t=e*f, including all five printed terms.
m.mp.dps=60
a,b,h,d=map(m.mpf,(2,1,2,1))
e=(a*a-b*b)/(a*a+4*h*h);f=(a*a-b*b)/(a*a)
k=f-e;l=2*(f+e);t=e*f
D=[b*m.sqrt(a*a+4*h*h)/(a*a)];D.append(k*D[0]/4)
for j in range(2,500):
 v=(k+(j-1)*l)*D[-1]
 if j>2:v-=m.mpf((j-2)*(2*j-3))/(j-1)*t*D[-2]
 D.append(m.mpf(2*j-1)/(4*j*j)*v)
closed=D[0]*2/m.pi*m.quad(lambda u:m.sqrt((1-e*m.sin(u)**2)/(1-f*m.sin(u)**2)),[0,m.pi/2])
assert abs(sum(D)-closed)<m.mpf('1e-55')
literal=(1+a*a/(2*h*h)*(b/a+sum(D)))*d*d*m.pi/4
alpha,beta,r=a/(2*h),b/(2*h),d/2
def integral(u):
 H=m.sqrt(alpha*alpha*m.cos(u)**2+beta*beta*m.sin(u)**2)
 Hp=(beta*beta-alpha*alpha)*m.sin(u)*m.cos(u)/H
 G=m.sqrt(1+H*H)
 P=r*(H+G);Pp=r*Hp*(1+H/G)
 return (P*P-Pp*Pp)/2
exact=m.quad(integral,[0,m.pi/2,m.pi,3*m.pi/2,2*m.pi])
print('cone a2,b1,h2,d1; printed recurrence area:',m.nstr(literal,45))
print('external cone tangency support-integral area:',m.nstr(exact,45))
print('difference:',m.nstr(exact-literal,45))
# Support P=r(H+sqrt(1+H²)) follows from offset tangent planes
# u·x-H*z=r*sqrt(1+H²), z=r. It is strictly convex as a sum of two
# ellipse support functions. Contact foot is on the cone generator,
# so this integral describes the locus of the sphere's plane contact.
assert exact>literal
print('sphere rule A1,B3,C3:17pi/16 exceeds whole sphere area pi')
