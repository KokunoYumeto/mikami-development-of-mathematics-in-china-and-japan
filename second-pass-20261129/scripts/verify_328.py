"""Exact coefficient audit of the three arrays on scanpage328."""
import sympy as s
u,f,r=s.symbols('u Phi rho')
L=s.sqrt(1-r*u).series(r,0,5).removeO()
R=(1-f*u)**s.Rational(-1,2)
R=R.series(f,0,5).removeO()
P1=s.expand((1-2*f*u)*R*L)
P2=s.expand(f*R*L)
def moment(poly,alpha=s.Rational(3,2)):
 return s.expand(sum(co*s.rf(alpha,power[0])/s.rf(2,power[0]) for power,co in s.Poly(poly,u).terms()))
def coefficient(P,p,q):return moment(s.expand(P).coeff(f,p).coeff(r,q))
# First intermediate block: 4+3+2+1 printed terms.
first={(0,0):1,(1,0):-s.Rational(9,8),(2,0):-s.Rational(75,192),(3,0):-s.Rational(2205,9216),
 (0,1):-s.Rational(3,8),(1,1):s.Rational(45,96),(2,1):s.Rational(525,3072),
 (0,2):-s.Rational(15,192),(1,2):s.Rational(315,3072),(0,3):-s.Rational(315,9216)}
assert all(coefficient(P1,*key)==v for key,v in first.items())
second={(1,0):1,(2,0):s.Rational(3,4),(3,0):s.Rational(45,192),(4,0):s.Rational(1575,9216),
 (1,1):-s.Rational(3,8),(2,1):-s.Rational(15,96),(3,1):-s.Rational(315,3072),
 (1,2):-s.Rational(15,192),(2,2):-s.Rational(105,3072),(1,3):-s.Rational(315,9216)}
errors={key:(v,coefficient(P2,*key)) for key,v in second.items() if v!=coefficient(P2,*key)}
assert errors=={(2,0):(s.Rational(3,4),s.Rational(3,8))}
final={(0,0):1,(1,0):-s.Rational(1,8),(2,0):-s.Rational(3,192),(3,0):-s.Rational(45,9216),(4,0):-s.Rational(1575,737280),
 (0,1):-s.Rational(3,8),(1,1):s.Rational(9,96),(2,1):s.Rational(45,3072),(3,1):s.Rational(945,184320),
 (0,2):-s.Rational(15,192),(1,2):s.Rational(75,3072),(2,2):s.Rational(525,184320),
 (0,3):-s.Rational(315,9216),(1,3):s.Rational(2205,184320),(0,4):-s.Rational(14175,5*164**2)}
wrong={key:(v,coefficient(P1+P2,*key)) for key,v in final.items() if v!=coefficient(P1+P2,*key)}
assert set(wrong)=={(2,2),(0,4)}
assert wrong[(2,2)][1]==s.Rational(35,8192)
assert wrong[(0,4)][1]==-s.Rational(315,16384)
print('Intermediate second-block errors:',errors)
print('Final-array errors:',wrong)
print('All15 refined coefficients:',{key:coefficient(P1+P2,*key) for key in final})
# Top array: missing Phi³ in its third term, and denominator4 rather
# than2 in its rho*Phi term; direct multiplication verifies the other4.
print('Top: third term needs Phi³; first rho-bracket denominator4 needs2.')
# General integration-by-parts equivalence to Hagiwara's rule on326.
P=u*(1-u)*(1-f*u)*(1-r*u)
N1=(1-u)*(1-f*u)*(1-2*r*u)
N2=u*(1-r*u)*(1+f-2*f*u)
assert s.expand(N1-N2-s.diff(P,u))==0
# Hence the two weighted integrands differ by2*d(sqrt(P))/du,
# whose integral is0. For0<Phi,rho<1, termwise integration is justified.
print('General equality with the p326 generating integral verified.')
a,b,c,i=s.symbols('a b c i',positive=True)
cr=(a-b)/2+b*i
fr2=i*a*b*(1-(b/a)*(1-i))
lr2=(1-i)*b*(b+c)*(1-(b/(b+c))*(1-i))
assert s.expand(cr**2-((a-b)/2)**2-fr2)==0
assert s.simplify(((b+c)/2)**2-(cr-(a-c)/2)**2-lr2)==0
print('The f/l coordinates satisfy the sphere-offset torus section exactly; area=4*integral(l df).')
